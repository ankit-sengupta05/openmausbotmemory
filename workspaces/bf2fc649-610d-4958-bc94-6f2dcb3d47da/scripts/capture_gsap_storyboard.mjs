#!/usr/bin/env node
/**
 * Cyclops / Aura HTML & GSAP Storyboard Keyframe Capture CLI
 *
 * Captures keyframe beat stills directly from an HTML/GSAP or HyperFrames composition
 * using headless Chrome/Edge DevTools Protocol (no full video render, no extra npm deps),
 * then compiles them into an edge-to-edge timestamped contact sheet via
 * storyboard_contact_sheet.py.
 */

import fs from "node:fs";
import path from "node:path";
import os from "node:os";
import { spawn, spawnSync } from "node:child_process";
import { fileURLToPath, pathToFileURL } from "node:url";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

function parseArgs(argv) {
  const args = {
    aspect: "auto",
    fps: 60,
    quality: 90,
    subsecond: false,
    keepFrames: false,
  };
  for (let i = 2; i < argv.length; i++) {
    const k = argv[i];
    if (k === "--html") args.html = argv[++i];
    else if (k === "--beats") args.beats = argv[++i];
    else if (k === "--out") args.out = argv[++i];
    else if (k === "--aspect") args.aspect = argv[++i];
    else if (k === "--width") args.width = Number(argv[++i]);
    else if (k === "--height") args.height = Number(argv[++i]);
    else if (k === "--frames-dir") args.framesDir = argv[++i];
    else if (k === "--fps") args.fps = Number(argv[++i]);
    else if (k === "--quality") args.quality = Number(argv[++i]);
    else if (k === "--subsecond") args.subsecond = true;
    else if (k === "--keep-frames") args.keepFrames = true;
    else if (k === "--help" || k === "-h") args.help = true;
    else throw new Error(`Unknown argument: ${k}`);
  }
  return args;
}

function parseBeats(beatsArg, fps = 60) {
  if (!beatsArg) throw new Error("--beats is required");
  if (fs.existsSync(beatsArg) && fs.statSync(beatsArg).isFile()) {
    const raw = JSON.parse(fs.readFileSync(beatsArg, "utf-8"));
    return raw.map((entry) => {
      if (typeof entry === "number") return { t: entry, label: null };
      if (typeof entry === "object" && entry !== null) {
        let t = 0;
        if ("t" in entry) t = Number(entry.t);
        else if ("timestamp_sec" in entry) t = Number(entry.timestamp_sec);
        else if ("frame" in entry) t = Number(entry.frame) / fps;
        else throw new Error(`Unsupported beat entry: ${JSON.stringify(entry)}`);
        return { t, label: entry.label ?? null };
      }
      throw new Error(`Unsupported beat entry: ${entry}`);
    });
  }
  return beatsArg
    .split(",")
    .map((s) => s.trim())
    .filter(Boolean)
    .map((tok) => {
      if (/^f\d+$/i.test(tok)) return { t: Number(tok.slice(1)) / fps, label: null };
      if (/^\d+f$/i.test(tok)) return { t: Number(tok.slice(0, -1)) / fps, label: null };
      if (tok.includes(":")) {
        const [m, s] = tok.split(":");
        return { t: Number(m) * 60 + Number(s), label: null };
      }
      return { t: Number(tok), label: null };
    });
}

function findBrowser() {
  const candidates = [
    process.env.CHROME_PATH,
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe",
    "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe",
    "C:\\Program Files\\Microsoft\\Edge\\Application\\msedge.exe",
    "/usr/bin/google-chrome",
    "/usr/bin/chromium",
    "/usr/bin/chromium-browser",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
  ].filter(Boolean);

  for (const p of candidates) {
    if (fs.existsSync(p)) return p;
  }
  throw new Error("No Chrome/Chromium/Edge binary found. Set CHROME_PATH.");
}

function detectHtmlDims(htmlPath) {
  if (!fs.existsSync(htmlPath)) return null;
  const src = fs.readFileSync(htmlPath, "utf-8");
  const wMatch = src.match(/data-width\s*=\s*["'](\d+)["']/i);
  const hMatch = src.match(/data-height\s*=\s*["'](\d+)["']/i);
  if (wMatch && hMatch) {
    return { width: Number(wMatch[1]), height: Number(hMatch[1]) };
  }
  return null;
}

class CDPClient {
  constructor(wsUrl) {
    this.ws = new WebSocket(wsUrl);
    this.nextId = 1;
    this.pending = new Map();
    this.listeners = new Map();
    this.openPromise = new Promise((resolve, reject) => {
      this.ws.addEventListener("open", resolve, { once: true });
      this.ws.addEventListener("error", reject, { once: true });
    });
    this.ws.addEventListener("message", (evt) => {
      const msg = JSON.parse(typeof evt.data === "string" ? evt.data : evt.data.toString());
      if (msg.id && this.pending.has(msg.id)) {
        const { resolve, reject } = this.pending.get(msg.id);
        this.pending.delete(msg.id);
        if (msg.error) reject(new Error(msg.error.message || JSON.stringify(msg.error)));
        else resolve(msg.result);
      } else if (msg.method && this.listeners.has(msg.method)) {
        for (const fn of this.listeners.get(msg.method)) fn(msg.params || {});
      }
    });
  }
  async connect() {
    await this.openPromise;
  }
  send(method, params = {}) {
    const id = this.nextId++;
    return new Promise((resolve, reject) => {
      this.pending.set(id, { resolve, reject });
      this.ws.send(JSON.stringify({ id, method, params }));
    });
  }
  once(method, timeoutMs = 15000) {
    return new Promise((resolve, reject) => {
      const timer = setTimeout(() => {
        reject(new Error(`Timed out waiting for CDP event: ${method}`));
      }, timeoutMs);
      const handler = (params) => {
        clearTimeout(timer);
        const list = this.listeners.get(method) || [];
        this.listeners.set(
          method,
          list.filter((fn) => fn !== handler)
        );
        resolve(params);
      };
      if (!this.listeners.has(method)) this.listeners.set(method, []);
      this.listeners.get(method).push(handler);
    });
  }
  close() {
    try {
      this.ws.close();
    } catch {}
  }
}

async function launchBrowserAndConnect(browserPath, userDataDir) {
  const proc = spawn(
    browserPath,
    [
      "--headless=new",
      "--disable-gpu",
      "--no-first-run",
      "--no-default-browser-check",
      "--disable-background-timer-throttling",
      "--disable-renderer-backgrounding",
      "--allow-file-access-from-files",
      "--remote-debugging-port=0",
      `--user-data-dir=${userDataDir}`,
      "about:blank",
    ],
    { stdio: ["ignore", "pipe", "pipe"] }
  );

  const wsBrowserUrl = await new Promise((resolve, reject) => {
    let buf = "";
    const timer = setTimeout(() => reject(new Error("Timed out waiting for DevTools port")), 15000);
    const onData = (chunk) => {
      buf += chunk.toString();
      const m = buf.match(/DevTools listening on (ws:\/\/[^\s]+)/);
      if (m) {
        clearTimeout(timer);
        resolve(m[1]);
      }
    };
    proc.stderr.on("data", onData);
    proc.stdout.on("data", onData);
    proc.on("exit", (code) => {
      clearTimeout(timer);
      reject(new Error(`Browser exited early with code ${code}: ${buf}`));
    });
  });

  const u = new URL(wsBrowserUrl);
  const res = await fetch(`http://${u.host}/json/list`);
  const targets = await res.json();
  const pageTarget = targets.find((t) => t.type === "page") || targets[0];
  if (!pageTarget?.webSocketDebuggerUrl) {
    throw new Error("Could not find page WebSocket debugger URL");
  }
  const cdp = new CDPClient(pageTarget.webSocketDebuggerUrl);
  await cdp.connect();
  return { proc, cdp };
}

async function main() {
  const args = parseArgs(process.argv);
  if (args.help || !args.html || !args.out || !args.beats) {
    console.log(
      "Usage: node capture_gsap_storyboard.mjs --html <native-layout-index.html> --beats <0,0.5,1.0|beats.json> --out <sheet.jpg> [--aspect auto|16:9|9:16] [--width W --height H] [--frames-dir DIR] [--fps 60] [--quality 90] [--subsecond] [--keep-frames]"
    );
    process.exit(args.help ? 0 : 1);
  }

  const beats = parseBeats(args.beats, args.fps);
  const isUrl = /^https?:\/\//i.test(args.html) || /^file:\/\//i.test(args.html);
  const htmlAbs = isUrl ? args.html : path.resolve(args.html);
  const targetUrl = isUrl ? args.html : pathToFileURL(htmlAbs).href;
  const outAbs = path.resolve(args.out);

  let width = args.width;
  let height = args.height;
  if (!width || !height) {
    const htmlDims = isUrl ? null : detectHtmlDims(htmlAbs);
    if (args.aspect === "16:9") {
      width = 1920;
      height = 1080;
    } else if (args.aspect === "9:16") {
      width = 1080;
      height = 1920;
    } else if (htmlDims) {
      width = htmlDims.width;
      height = htmlDims.height;
    } else {
      width = 1080;
      height = 1920;
    }
  }
  const resolvedAspect = args.aspect !== "auto" ? args.aspect : height > width ? "9:16" : "16:9";

  const userFramesDir = Boolean(args.framesDir);
  const framesDir = args.framesDir
    ? path.resolve(args.framesDir)
    : fs.mkdtempSync(path.join(os.tmpdir(), "aura_gsap_sb_"));
  fs.mkdirSync(framesDir, { recursive: true });

  const userDataDir = fs.mkdtempSync(path.join(os.tmpdir(), "aura_chrome_prof_"));
  const browserPath = findBrowser();
  const { proc, cdp } = await launchBrowserAndConnect(browserPath, userDataDir);

  const manifestEntries = [];
  try {
    await cdp.send("Page.enable");
    await cdp.send("Runtime.enable");
    await cdp.send("Emulation.setDeviceMetricsOverride", {
      width,
      height,
      deviceScaleFactor: 1,
      mobile: false,
    });

    const loaded = cdp.once("Page.loadEventFired", 20000);
    await cdp.send("Page.navigate", { url: targetUrl });
    await loaded;

    await cdp.send("Runtime.evaluate", {
      expression: `(async () => {
        if (document.fonts && document.fonts.ready) await document.fonts.ready;
        if (window.gsap && window.gsap.globalTimeline) window.gsap.globalTimeline.pause(0);
        return true;
      })()`,
      awaitPromise: true,
    });

    for (let i = 0; i < beats.length; i++) {
      const { t, label } = beats[i];
      await cdp.send("Runtime.evaluate", {
        expression: `(async () => {
          const targetT = ${Number(t)};
          if (typeof window.__hfSeek === 'function') {
            await window.__hfSeek(targetT);
          } else if (typeof window.__seek === 'function') {
            await window.__seek(targetT);
          } else {
            if (window.gsap) {
              if (window.tl && typeof window.tl.pause === 'function') {
                window.tl.pause(targetT, false);
              } else if (window.timeline && typeof window.timeline.pause === 'function') {
                window.timeline.pause(targetT, false);
              }
              if (window.gsap.globalTimeline) {
                window.gsap.globalTimeline.pause(targetT, false);
              }
              if (window.gsap.ticker && typeof window.gsap.ticker.tick === 'function') {
                window.gsap.ticker.tick();
              }
            }
            if (document.getAnimations) {
              for (const anim of document.getAnimations()) {
                try {
                  anim.pause();
                  anim.currentTime = targetT * 1000;
                } catch {}
              }
            }
          }
          await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
          return true;
        })()`,
        awaitPromise: true,
      });

      const shot = await cdp.send("Page.captureScreenshot", {
        format: "png",
        fromSurface: true,
      });

      const fname = `beat_${String(i).padStart(3, "0")}_${t.toFixed(2)}s.png`;
      fs.writeFileSync(path.join(framesDir, fname), Buffer.from(shot.data, "base64"));
      manifestEntries.push({
        file: fname,
        t: Number(t.toFixed(3)),
        ...(label ? { label } : {}),
      });
    }
  } finally {
    cdp.close();
    try {
      proc.kill("SIGKILL");
    } catch {}
    try {
      fs.rmSync(userDataDir, { recursive: true, force: true });
    } catch {}
  }

  const manifestPath = path.join(framesDir, "storyboard_beats.json");
  fs.writeFileSync(manifestPath, JSON.stringify(manifestEntries, null, 2), "utf-8");

  const packerPath = path.join(__dirname, "storyboard_contact_sheet.py");
  const pyArgs = [
    packerPath,
    "storyboard",
    "--frames-dir",
    framesDir,
    "--manifest",
    manifestPath,
    "--out",
    outAbs,
    "--aspect",
    resolvedAspect,
    "--fps",
    String(args.fps),
    "--quality",
    String(args.quality),
  ];
  if (args.subsecond) pyArgs.push("--subsecond");

  const res = spawnSync("python", pyArgs, { encoding: "utf-8" });
  if (res.status !== 0) {
    console.error(res.stderr || res.stdout);
    process.exit(res.status || 1);
  }

  console.log(res.stdout.trim());

  if (!args.keepFrames && !userFramesDir) {
    try {
      fs.rmSync(framesDir, { recursive: true, force: true });
    } catch {}
  }
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
