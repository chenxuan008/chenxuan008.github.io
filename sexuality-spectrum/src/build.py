#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""用 Python 生成「性取向光谱测试」网页。

    python build.py            # 生成 dist/index.html 与 dist/quiz-data.js
    python build.py out.html   # 指定输出路径（题库文件写在同目录）

页面里的题库、权重、结果文案全部来自 quiz_core.py，
脚本只负责把它们写成独立的 quiz-data.js，并注入 HTML 模板、样式与交互。
"""

import json
import sys
from pathlib import Path

from quiz_core import DIMS, LABELS, QUESTIONS, RESULTS

ROOT = Path(__file__).resolve().parent

CSS = """
:root{--bg:#0b0714;--ink:#f4f0ff;--muted:rgba(244,240,255,.62);--faint:rgba(244,240,255,.38);--line:rgba(255,255,255,.11);--pink:#ff9ec4;--violet:#b79cff;--teal:#7fd4c1;--amber:#ffd48a;--blue:#8fb8ff;--grad:linear-gradient(135deg,#ff9ec4,#b79cff 52%,#8fb8ff)}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;min-height:100vh;background:var(--bg);color:var(--ink);line-height:1.75;letter-spacing:.01em;overflow-x:hidden;
font-family:"Noto Sans SC","PingFang SC","Hiragino Sans GB","Microsoft YaHei",system-ui,sans-serif}
.bg{position:fixed;inset:0;z-index:0;overflow:hidden;pointer-events:none}
.bg i{position:absolute;border-radius:50%;filter:blur(90px);opacity:.55;display:block}
.bg i:nth-child(1){width:64vw;height:64vw;min-width:420px;min-height:420px;left:-16vw;top:-18vw;
background:radial-gradient(circle,rgba(183,156,255,.55),rgba(183,156,255,0) 68%);animation:f1 18s ease-in-out infinite}
.bg i:nth-child(2){width:58vw;height:58vw;min-width:380px;min-height:380px;right:-14vw;bottom:-16vw;
background:radial-gradient(circle,rgba(255,158,196,.42),rgba(255,158,196,0) 70%);animation:f2 22s ease-in-out infinite}
.bg i:nth-child(3){width:42vw;height:42vw;min-width:300px;min-height:300px;left:52%;top:34%;
background:radial-gradient(circle,rgba(127,212,193,.22),rgba(127,212,193,0) 70%);animation:f1 26s ease-in-out infinite reverse}
@keyframes f1{0%,100%{transform:none}50%{transform:translate3d(6vw,5vh,0)}}
@keyframes f2{0%,100%{transform:none}50%{transform:translate3d(-5vw,-6vh,0)}}
.shell{position:relative;z-index:2;max-width:820px;margin:0 auto;padding:clamp(20px,4.5vw,44px) clamp(16px,4vw,28px) 64px}
.card{background:rgba(255,255,255,.055);border:1px solid var(--line);border-radius:26px;padding:clamp(22px,4.6vw,42px);
backdrop-filter:blur(22px) saturate(140%);-webkit-backdrop-filter:blur(22px) saturate(140%);
box-shadow:0 30px 80px -40px rgba(0,0,0,.9),inset 0 1px 0 rgba(255,255,255,.06)}
.view{display:none}
.view.on{display:block;animation:vin .55s cubic-bezier(.22,1,.36,1)}
@keyframes vin{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
.eyebrow{display:inline-flex;align-items:center;gap:8px;font-size:11px;letter-spacing:.34em;text-transform:uppercase;color:var(--faint);margin:0 0 18px}
.eyebrow em{display:inline-block;width:22px;height:1px;background:var(--grad)}
h1,h2,h3,.serif{font-family:"Noto Serif SC","Songti SC",Georgia,serif}
h1{font-size:clamp(32px,7.4vw,58px);line-height:1.18;font-weight:900;margin:0 0 18px;letter-spacing:.02em;
background:linear-gradient(120deg,#fff 8%,#ffd7e6 42%,#cbb6ff 74%,#fff);-webkit-background-clip:text;background-clip:text;color:transparent}
.lead{font-size:clamp(14px,3.4vw,16px);color:var(--muted);margin:0 0 26px;max-width:56ch}
.lead b{color:var(--ink);font-weight:500}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 30px}
.chip{font-size:12px;color:var(--muted);padding:7px 13px;border-radius:100px;border:1px solid var(--line);background:rgba(255,255,255,.04)}
.chip b{color:var(--ink);font-weight:600}
.demo{margin:0 0 34px}
.demo .bar{height:12px;border-radius:100px;position:relative;opacity:.9;box-shadow:0 0 30px -6px rgba(183,156,255,.55);
background:linear-gradient(90deg,#7fd4c1,#b79cff,#ff9ec4)}
.demo .bar:after{content:"";position:absolute;inset:0;border-radius:100px;background:linear-gradient(90deg,transparent,rgba(255,255,255,.45),transparent);
background-size:220% 100%;animation:sweep 4.2s linear infinite}
@keyframes sweep{from{background-position:120% 0}to{background-position:-120% 0}}
.demo .ticks{display:flex;justify-content:space-between;margin-top:10px;font-size:11.5px;color:var(--faint);letter-spacing:.06em}
.btn{appearance:none;border:0;cursor:pointer;font-family:inherit;font-size:15px;font-weight:600;letter-spacing:.02em;padding:16px 30px;
border-radius:100px;color:#1a0d20;background:var(--grad);box-shadow:0 18px 44px -18px rgba(255,158,196,.75);
transition:transform .28s cubic-bezier(.22,1,.36,1),box-shadow .28s,filter .28s;display:inline-flex;align-items:center;justify-content:center;gap:10px}
.btn:hover{transform:translateY(-2px);box-shadow:0 22px 52px -18px rgba(183,156,255,.85);filter:brightness(1.05)}
.btn:active{transform:scale(.99)}
.btn[disabled]{opacity:.4;cursor:not-allowed;box-shadow:none;transform:none;filter:grayscale(.3)}
.btn.block{width:100%}
.btn.ghost{background:transparent;color:var(--ink);border:1px solid var(--line);box-shadow:none;font-weight:500}
.btn.ghost:hover{background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.24)}
.gate{display:flex;gap:12px;align-items:flex-start;padding:16px 18px;border-radius:16px;margin:0 0 22px;cursor:pointer;
border:1px solid var(--line);background:rgba(255,255,255,.03);font-size:13px;color:var(--muted);line-height:1.6;transition:.25s}
.gate:hover{border-color:rgba(255,255,255,.2)}
.gate.on{border-color:rgba(183,156,255,.6);background:rgba(183,156,255,.09)}
.gate input{appearance:none;width:20px;height:20px;margin:1px 0 0;flex:0 0 20px;border:1.5px solid rgba(255,255,255,.3);border-radius:6px;
background:transparent;position:relative;cursor:pointer;transition:.22s}
.gate input:checked{background:var(--grad);border-color:transparent}
.gate input:checked:after{content:"";position:absolute;left:6px;top:2px;width:5px;height:10px;border:solid #1a0d20;border-width:0 2px 2px 0;transform:rotate(42deg)}
.disclaimer{font-size:12px;line-height:1.7;color:var(--faint);margin:18px 0 0}
.disclaimer b{color:var(--muted);font-weight:500}
.qtop{display:flex;align-items:center;justify-content:space-between;gap:16px;margin:0 0 18px}
.qcount{font-size:12px;letter-spacing:.18em;color:var(--faint);font-variant-numeric:tabular-nums}
.qcount b{color:var(--ink);font-size:15px;font-weight:600}
.track{height:4px;border-radius:100px;background:rgba(255,255,255,.08);overflow:hidden;margin:0 0 34px}
.track i{display:block;height:100%;width:0;border-radius:100px;background:var(--grad);transition:width .5s cubic-bezier(.22,1,.36,1);
box-shadow:0 0 16px rgba(183,156,255,.7)}
.qtext{font-family:"Noto Serif SC","Songti SC",Georgia,serif;font-size:clamp(20px,5vw,29px);line-height:1.5;font-weight:700;margin:0 0 8px}
.qhint{font-size:12.5px;color:var(--faint);margin:0 0 26px;min-height:20px}
.opts{display:grid;gap:10px}
.opt{display:flex;align-items:center;gap:14px;width:100%;text-align:left;font-family:inherit;font-size:clamp(14px,3.5vw,15.5px);
line-height:1.55;color:var(--ink);padding:16px 18px;border-radius:16px;cursor:pointer;border:1px solid var(--line);
background:rgba(255,255,255,.028);transition:transform .22s cubic-bezier(.22,1,.36,1),border-color .22s,background .22s}
.opt .dot{width:20px;height:20px;flex:0 0 20px;border-radius:50%;border:1.5px solid rgba(255,255,255,.28);position:relative;transition:.22s}
.opt:hover{background:rgba(255,255,255,.065);border-color:rgba(255,255,255,.26);transform:translateX(3px)}
.opt.sel{border-color:transparent;background:linear-gradient(135deg,rgba(255,158,196,.2),rgba(183,156,255,.18));
box-shadow:0 0 0 1px rgba(183,156,255,.55) inset,0 14px 34px -22px rgba(183,156,255,.9)}
.opt.sel .dot{border-color:transparent;background:var(--grad)}
.opt.sel .dot:after{content:"";position:absolute;inset:6px;border-radius:50%;background:#1a0d20}
.qfoot{display:flex;align-items:center;justify-content:space-between;gap:14px;margin:26px 0 0}
.linkbtn{appearance:none;background:none;border:0;color:var(--faint);font-family:inherit;font-size:13px;cursor:pointer;padding:8px 2px;transition:color .2s}
.linkbtn:hover{color:var(--ink)}
.linkbtn[disabled]{opacity:.3;cursor:default}
.re-eyebrow{font-size:11px;letter-spacing:.32em;color:var(--faint);margin:0 0 12px;text-transform:uppercase}
.re-title{font-family:"Noto Serif SC",Georgia,serif;font-size:clamp(27px,7vw,44px);line-height:1.24;font-weight:900;margin:0 0 10px;
background:linear-gradient(120deg,#ffd7e6,#cbb6ff 60%,#a8e6da);-webkit-background-clip:text;background-clip:text;color:transparent}
.re-en{font-size:12px;letter-spacing:.26em;text-transform:uppercase;color:var(--faint);margin:0 0 18px}
.re-tag{font-size:clamp(14px,3.6vw,16px);color:var(--muted);margin:0 0 28px;max-width:58ch}
.pin-wrap{margin:0 0 30px}
.pin-bar{height:14px;border-radius:100px;position:relative;background:linear-gradient(90deg,#7fd4c1,#b79cff,#ff9ec4)}
.pin{position:absolute;top:50%;left:0;width:26px;height:26px;border-radius:50%;transform:translate(-50%,-50%);background:#fff;
box-shadow:0 0 0 5px rgba(11,7,20,.85),0 0 28px rgba(255,255,255,.75);transition:left 1.1s cubic-bezier(.22,1,.36,1);display:grid;place-items:center}
.pin:after{content:"";width:9px;height:9px;border-radius:50%;background:var(--bg)}
.pin-labels{display:flex;justify-content:space-between;font-size:11.5px;color:var(--faint);margin-top:12px;letter-spacing:.06em}
.pin-read{font-size:12.5px;color:var(--muted);margin-top:12px}
.pin-read b{color:var(--ink);font-weight:600;font-variant-numeric:tabular-nums}
.dims{display:grid;gap:16px;margin:0 0 8px}
.dim .head{display:flex;justify-content:space-between;align-items:baseline;font-size:13px;margin-bottom:7px}
.dim .name{color:var(--muted)}
.dim .val{font-variant-numeric:tabular-nums;font-weight:600;font-size:14px}
.dim .rail{height:7px;border-radius:100px;background:rgba(255,255,255,.075);overflow:hidden}
.dim .fill{height:100%;width:0;border-radius:100px;transition:width 1.15s cubic-bezier(.22,1,.36,1)}
.dim.het .fill{background:linear-gradient(90deg,#5fbca9,#7fd4c1)}
.dim.homo .fill{background:linear-gradient(90deg,#ff8fb1,#ffb9d4)}
.dim.bi .fill{background:linear-gradient(90deg,#9d80ff,#c4b1ff)}
.dim.ace .fill{background:linear-gradient(90deg,#f0bd68,#ffd48a)}
.dim.q .fill{background:linear-gradient(90deg,#6f9dff,#8fb8ff)}
.dim.het .val{color:var(--teal)}.dim.homo .val{color:var(--pink)}.dim.bi .val{color:var(--violet)}.dim.ace .val{color:var(--amber)}.dim.q .val{color:var(--blue)}
.section{margin:34px 0 0;padding:26px 0 0;border-top:1px solid var(--line)}
.section h3{font-size:17px;font-weight:700;margin:0 0 12px}
.section p{font-size:14.5px;color:var(--muted);margin:0 0 14px;line-height:1.85}
.section p:last-child{margin-bottom:0}
.traits{list-style:none;padding:0;margin:0 0 14px;display:grid;gap:9px}
.traits li{position:relative;padding-left:22px;font-size:14px;color:var(--muted);line-height:1.7}
.traits li:before{content:"";position:absolute;left:4px;top:.62em;width:6px;height:6px;border-radius:50%;background:var(--grad)}
.note{font-size:13px;color:var(--muted);padding:15px 17px;border-radius:14px;background:rgba(183,156,255,.09);
border:1px solid rgba(183,156,255,.24);line-height:1.75}
.note b{color:var(--ink)}
.actions{display:flex;flex-wrap:wrap;gap:10px;margin:30px 0 0}
.actions .btn{flex:1 1 180px}
details{background:rgba(255,255,255,.03);border:1px solid var(--line);border-radius:16px;padding:0 18px;margin:0 0 10px}
summary{cursor:pointer;padding:15px 0;font-size:14px;font-weight:600;list-style:none;display:flex;justify-content:space-between;align-items:center}
summary::-webkit-details-marker{display:none}
summary:after{content:"+";color:var(--faint);font-size:18px;font-weight:400;transition:transform .25s}
details[open] summary:after{content:"-"}
details .body{padding:0 0 16px;font-size:13.5px;color:var(--muted);line-height:1.8}
footer{position:relative;z-index:2;max-width:820px;margin:0 auto;padding:0 clamp(16px,4vw,28px) 52px}
.gh-card{display:block;text-decoration:none;color:inherit;background:rgba(255,255,255,.05);border:1px solid var(--line);
border-radius:20px;padding:16px;transition:border-color .25s,background .25s,transform .25s cubic-bezier(.22,1,.36,1)}
.gh-card:hover{border-color:rgba(183,156,255,.45);background:rgba(255,255,255,.07);transform:translateY(-2px)}
.gh-top{display:flex;align-items:center;gap:14px}
.gh-logo{width:46px;height:46px;flex:0 0 46px;border-radius:13px;background:#fff;display:grid;place-items:center}
.gh-logo svg{width:27px;height:27px;fill:#0b0714}
.gh-meta{min-width:0}
.gh-name{display:block;font-size:15px;font-weight:600;margin:0;color:var(--ink)}
.gh-path{display:block;font-size:11.5px;color:var(--faint);margin:3px 0 0;word-break:break-all;letter-spacing:.01em}
.gh-btn{display:flex;align-items:center;justify-content:center;gap:6px;margin-top:14px;padding:12px;border-radius:12px;
border:1px solid rgba(127,212,193,.42);background:rgba(127,212,193,.08);color:#a8e6da;font-size:14px;font-weight:600;transition:.25s}
.gh-btn i{font-style:normal}
.gh-card:hover .gh-btn{background:rgba(127,212,193,.16);border-color:rgba(127,212,193,.7)}
.foot-lines{margin:22px 0 0;text-align:center;font-size:11.5px;line-height:2;color:rgba(244,240,255,.4)}
.foot-lines a{color:rgba(244,240,255,.62);text-decoration:underline;text-underline-offset:3px}
.foot-lines .warn{display:block;margin-top:10px;font-size:12px;letter-spacing:.04em;color:rgba(255,212,138,.72)}
.toast{position:fixed;left:50%;bottom:32px;transform:translate(-50%,20px);background:rgba(20,12,32,.92);
border:1px solid rgba(255,255,255,.16);color:var(--ink);font-size:13px;padding:11px 20px;border-radius:100px;
opacity:0;pointer-events:none;transition:.3s;z-index:99;backdrop-filter:blur(10px)}
.toast.on{opacity:1;transform:translate(-50%,0)}
@media (max-width:520px){.card{padding:22px 18px;border-radius:22px}.btn{padding:15px 22px;font-size:14.5px}
.actions .btn{flex:1 1 100%}.qfoot{margin-top:20px}}
@media (prefers-reduced-motion:reduce){*{animation-duration:.001ms!important;transition-duration:.001ms!important}}
"""

APP_JS = r"""
(function(){
  var D = window.__QUIZ__;
  var KEYS = D.dims, TOTAL = D.questions.length;
  var state = { i: 0, ans: new Array(TOTAL).fill(null) };
  var $ = function(id){ return document.getElementById(id); };
  var vIntro = $("v-intro"), vQuiz = $("v-quiz"), vResult = $("v-result");

  function show(el){
    [vIntro, vQuiz, vResult].forEach(function(v){ v.classList.toggle("on", v === el); });
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  /* 成年确认 */
  var gate = $("gate"), age = $("age"), start = $("start");
  gate.addEventListener("click", function(e){
    e.preventDefault();
    age.checked = !age.checked;
    gate.classList.toggle("on", age.checked);
    start.disabled = !age.checked;
  });
  start.addEventListener("click", function(){
    state.i = 0; state.ans = new Array(TOTAL).fill(null);
    show(vQuiz); renderQ();
  });

  /* 答题 */
  function renderQ(){
    var i = state.i, q = D.questions[i];
    $("qNow").textContent = ("0" + (i + 1)).slice(-2);
    var pct = Math.round((i + 1) / TOTAL * 100);
    $("qPct").textContent = pct + "%";
    $("qBar").style.width = pct + "%";
    $("qText").textContent = q.t;
    $("qHint").textContent = q.h || "选出最接近你真实感受的一项。";
    $("back").disabled = i === 0;
    var box = $("opts");
    box.innerHTML = "";
    q.o.forEach(function(o, k){
      var b = document.createElement("button");
      b.type = "button";
      b.className = "opt" + (state.ans[i] === k ? " sel" : "");
      b.innerHTML = '<span class="dot"></span><span></span>';
      b.lastChild.textContent = o.t;
      b.addEventListener("click", function(){
        state.ans[i] = k;
        Array.prototype.forEach.call(box.children, function(x){ x.classList.remove("sel"); });
        b.classList.add("sel");
        setTimeout(function(){
          if(i < TOTAL - 1){ state.i = i + 1; renderQ(); } else { finish(); }
        }, 230);
      });
      box.appendChild(b);
    });
    $("qText").animate([{opacity:0, transform:"translateY(10px)"}, {opacity:1, transform:"none"}],
      {duration:380, easing:"cubic-bezier(.22,1,.36,1)"});
  }
  $("back").addEventListener("click", function(){ if(state.i > 0){ state.i--; renderQ(); } });
  $("quit").addEventListener("click", function(){ show(vIntro); });
  document.addEventListener("keydown", function(e){
    if(!vQuiz.classList.contains("on")) return;
    var n = parseInt(e.key, 10);
    if(n >= 1 && n <= 5 && $("opts").children[n - 1]) $("opts").children[n - 1].click();
  });

  /* 计分：与 quiz_core.compute 同一套规则 */
  function calc(){
    var s = {}; KEYS.forEach(function(k){ s[k] = 0; });
    state.ans.forEach(function(a, i){
      if(a === null) return;
      var w = D.questions[i].o[a].w;
      for(var k in w){ s[k] += w[k]; }
    });
    var total = KEYS.reduce(function(x, k){ return x + s[k]; }, 0) || 1;
    var pct = {}, sum = 0;
    KEYS.forEach(function(k){ pct[k] = Math.round(s[k] / total * 100); sum += pct[k]; });
    if(sum !== 100){
      var big = KEYS.slice().sort(function(a, b){ return pct[b] - pct[a]; })[0];
      pct[big] += 100 - sum;
    }
    var win = KEYS[0];
    KEYS.forEach(function(k){ if(s[k] > s[win]) win = k; });
    var rank = KEYS.slice().sort(function(a, b){ return s[b] - s[a]; });
    var twin = null;
    if(rank[0] !== "q" && rank[1] !== "q" && s[rank[1]] > 0 && s[rank[0]] - s[rank[1]] <= 2) twin = [rank[0], rank[1]];
    var core = s.het + s.homo + s.bi;
    var pos = core > 0 ? Math.round((s.homo + s.bi * 0.5) / core * 100) : 50;
    return { pct: pct, win: win, twin: twin, pos: pos };
  }

  function finish(){
    var r = calc(), res = D.results[r.win];
    var title = res.title, en = res.en;
    if(r.twin){
      var a = D.results[r.twin[0]], b = D.results[r.twin[1]];
      title = a.title.replace("偏向", "") + " × " + b.title.replace("偏向", "");
      en = a.en.split("-")[0] + " & " + b.en.split("-")[0];
    }
    $("rTitle").textContent = title;
    $("rEn").textContent = en;
    $("rTag").textContent = res.tag;

    $("pin").style.left = "0%";
    requestAnimationFrame(function(){ $("pin").style.left = r.pos + "%"; });
    var side = r.pos < 35 ? "光谱靠异性端" : (r.pos > 65 ? "光谱靠同性端" : "光谱中间地带");
    $("pinRead").innerHTML = "你的位置：<b>" + side + "</b> · 探索指数 <b>" + r.pct.q + "%</b> · 吸引强度 <b>" + (100 - r.pct.ace) + "%</b>";

    var dims = $("dims");
    dims.innerHTML = "";
    KEYS.forEach(function(k){
      var d = document.createElement("div");
      d.className = "dim " + k;
      d.innerHTML = '<div class="head"><span class="name"></span><span class="val" data-v="' + r.pct[k] + '">0%</span></div>' +
                    '<div class="rail"><div class="fill"></div></div>';
      d.querySelector(".name").textContent = D.labels[k];
      dims.appendChild(d);
    });
    setTimeout(function(){
      KEYS.forEach(function(k, idx){
        var d = dims.children[idx];
        d.querySelector(".fill").style.width = r.pct[k] + "%";
        countUp(d.querySelector(".val"), r.pct[k]);
      });
    }, 120);

    var html = "";
    res.body.forEach(function(p){ html += "<p></p>"; });
    $("rBody").innerHTML = html;
    Array.prototype.forEach.call($("rBody").children, function(el, idx){ el.textContent = res.body[idx]; });
    var ul = document.createElement("ul");
    ul.className = "traits";
    res.traits.forEach(function(t){ var li = document.createElement("li"); li.textContent = t; ul.appendChild(li); });
    $("rBody").appendChild(ul);
    $("rNote").innerHTML = res.note;

    show(vResult);
    $("share").dataset.text = (function(){
      var parts = KEYS.map(function(k){ return D.labels[k] + " " + r.pct[k] + "%"; }).join(" · ");
      return "我在【性取向光谱测试】的结果是「" + title + "」\n" + parts + "\n性取向是一条光谱，不是三选一。你也来测测看？";
    })();
  }

  function countUp(el, target){
    var t0 = performance.now();
    function tick(now){
      var p = Math.min(1, (now - t0) / 1100);
      el.textContent = Math.round(target * (1 - Math.pow(1 - p, 3))) + "%";
      if(p < 1) requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  }

  /* 复制 */
  function toast(msg){
    var el = $("toast");
    el.textContent = msg;
    el.classList.add("on");
    clearTimeout(window.__tt);
    window.__tt = setTimeout(function(){ el.classList.remove("on"); }, 1900);
  }
  $("share").addEventListener("click", function(){
    var text = this.dataset.text || "";
    if(navigator.clipboard && navigator.clipboard.writeText){
      navigator.clipboard.writeText(text).then(function(){ toast("结果文案已复制"); },
        function(){ fallback(text); });
    } else { fallback(text); }
  });
  function fallback(text){
    var ta = document.createElement("textarea");
    ta.value = text; ta.style.position = "fixed"; ta.style.opacity = "0";
    document.body.appendChild(ta); ta.select();
    try { document.execCommand("copy"); toast("结果文案已复制"); }
    catch(e){ toast("请长按选中手动复制"); }
    document.body.removeChild(ta);
  }
  $("again").addEventListener("click", function(){
    state.i = 0; state.ans = new Array(TOTAL).fill(null);
    show(vQuiz); renderQ();
  });
})();
"""


def quiz_payload():
    """把 Python 里的题库、文案序列化成前端要用的结构。"""
    return {
        "dims": list(DIMS),
        "labels": LABELS,
        "questions": [
            {"t": q[0], "h": q[1], "o": [{"t": o[0], "w": dict(zip(DIMS, o[1]))} for o in q[2]]}
            for q in QUESTIONS
        ],
        "results": RESULTS,
    }


DATA_FILE = "quiz-data.js"


def data_js():
    """题库单独成文件，页面用 <script src="quiz-data.js"> 加载，改题时只需换这一个文件。"""
    body = json.dumps(quiz_payload(), ensure_ascii=False, separators=(",", ":"))
    return ("/* 由 src/build.py 从 src/quiz_core.py 生成，请勿手改 */\n"
            "window.__QUIZ__ = " + body + ";\n")


def render():
    html = TEMPLATE.replace("/*__CSS__*/", CSS).replace("/*__JS__*/", APP_JS)
    html = html.replace("__QCOUNT__", str(len(QUESTIONS)))
    return html


TEMPLATE = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>性取向光谱测试 · 18 题找到你的位置</title>
<meta name="description" content="一份面向成年人的性取向光谱自我探索测试：18 道题，绘制你的异性恋、同性恋、双性恋、无性恋与探索中五条曲线。仅供娱乐与自我了解，不构成任何诊断。">
<meta property="og:title" content="性取向光谱测试">
<meta property="og:description" content="18 道题，看看你在性取向光谱上的位置。仅供娱乐与自我探索。">
<meta name="theme-color" content="#0b0714">
<link rel="stylesheet" href="https://miaoda.feishu.cn/fonts/css2?family=Noto+Serif+SC:wght@400;600;700;900&family=Noto+Sans+SC:wght@300;400;500;700&display=swap">
<style>/*__CSS__*/</style>
</head>
<body>
<div class="bg"><i></i><i></i><i></i></div>

<main class="shell">

  <!-- 开始页 -->
  <section class="view on" id="v-intro">
    <div class="card">
      <p class="eyebrow"><em></em>Sexuality Spectrum · 光谱计划</p>
      <h1>性取向光谱测试</h1>
      <p class="lead">性取向不是三选一的按钮，而是一条有很多位置的光谱。有人二十岁就清楚，有人三十几岁才开始探索——
        <b>没有哪一种是「正常」，只有哪一种更像你。</b>__QCOUNT__ 道题，帮你把此刻的吸引线索，画成一张看得见的光谱图。</p>
      <div class="chips">
        <span class="chip"><b>__QCOUNT__</b> 道题</span>
        <span class="chip">约 <b>3</b> 分钟</span>
        <span class="chip">纯本地计算</span>
        <span class="chip">不收集任何信息</span>
      </div>
      <div class="demo">
        <div class="bar"></div>
        <div class="ticks"><span>异性恋</span><span>双／泛性恋</span><span>同性恋</span></div>
      </div>
      <label class="gate" id="gate">
        <input type="checkbox" id="age">
        <span>我已满 <b>20 周岁</b>，并理解本测试仅为娱乐与自我探索，不构成心理、医学或任何形式的诊断。</span>
      </label>
      <button class="btn block" id="start" disabled>开始测试 →</button>
      <p class="disclaimer"><b>关于结果：</b>测试只反映你此刻的回答倾向。标签是理解自己的工具，不是给你下的定义；
        性取向可能随时间和经历流动，最终怎么认同，只有你自己说了算。</p>
    </div>
  </section>

  <!-- 答题页 -->
  <section class="view" id="v-quiz">
    <div class="card">
      <div class="qtop">
        <span class="qcount">QUESTION <b id="qNow">01</b> / __QCOUNT__</span>
        <span class="qcount" id="qPct">6%</span>
      </div>
      <div class="track"><i id="qBar"></i></div>
      <h2 class="qtext" id="qText"></h2>
      <p class="qhint" id="qHint"></p>
      <div class="opts" id="opts"></div>
      <div class="qfoot">
        <button class="linkbtn" id="back" disabled>← 上一题</button>
        <button class="linkbtn" id="quit">退出测试</button>
      </div>
    </div>
  </section>

  <!-- 结果页 -->
  <section class="view" id="v-result">
    <div class="card">
      <p class="re-eyebrow">Your Result · 你的光谱</p>
      <h2 class="re-title" id="rTitle"></h2>
      <p class="re-en" id="rEn"></p>
      <p class="re-tag" id="rTag"></p>
      <div class="pin-wrap">
        <div class="pin-bar"><div class="pin" id="pin"></div></div>
        <div class="pin-labels"><span>异性端</span><span>中间地带</span><span>同性端</span></div>
        <p class="pin-read" id="pinRead"></p>
      </div>
      <div class="dims" id="dims"></div>
      <div class="section">
        <h3>这张图在说什么</h3>
        <div id="rBody"></div>
      </div>
      <div class="note" id="rNote"></div>
      <div class="actions">
        <button class="btn" id="share">复制结果文案</button>
        <button class="btn ghost" id="again">重新测一次</button>
      </div>
      <div class="section">
        <h3>那些常被弄混的词</h3>
        <details><summary>异性恋 / 同性恋</summary><div class="body">异性恋指主要被「与自己性别不同」的人吸引；同性恋指主要被「与自己性别相同」的人吸引。这个词过去多指男性，现在也涵盖所有被同性别吸引的人；女同性恋一般指被女性吸引的女性。</div></details>
        <details><summary>双性恋 / 泛性恋 / 半性恋</summary><div class="body">双性恋是被不止一个性别吸引；泛性恋是不论对方性别都会被吸引；半性恋是只有先建立了较深的情感联结，才可能产生性吸引。三者在光谱上位置不同，但常常被粗糙地归成一类。</div></details>
        <details><summary>无性恋 / 无浪漫倾向</summary><div class="body">无性恋指很少或几乎感受不到性吸引，但同样可能有情感需求、亲密关系甚至性行为；无浪漫倾向则是很少产生恋爱意义上的心动。二者可以同时存在，也可以只占其一。</div></details>
        <details><summary>质疑中 / 性别流动</summary><div class="body">「质疑中」指还在了解自己、暂时不给自己贴标签的状态，这不是模糊，而是一种诚实。「流动」指吸引对象或认同会随时间和经历改变——它同样是一种真实的存在方式。</div></details>
      </div>
    </div>
  </section>

</main>

<footer>
  <a class="gh-card" href="https://github.com/chenxuan008/chenxuan008.github.io/tree/main/sexuality-spectrum" target="_blank" rel="noopener" aria-label="在 GitHub 打开本项目">
    <span class="gh-top">
      <span class="gh-logo"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0 0 16 8c0-4.42-3.58-8-8-8z"/></svg></span>
      <span class="gh-meta">
        <span class="gh-name">GitHub 项目仓库</span>
        <span class="gh-path">github.com/chenxuan008/chenxuan008.github.io/sexuality-spectrum</span>
      </span>
    </span>
    <span class="gh-btn">打开项目 <i>↗</i></span>
  </a>
  <div class="foot-lines">
    © 2026 性取向光谱测试 · 仅供娱乐与自我探索，不构成任何诊断<br>
    本站由 <a href="https://chenxuan008.github.io/" target="_blank" rel="noopener">chenxuan008.github.io</a> 托管<br>
    如有问题联系宸轩：bhu890000984456
    <span class="warn">以上信息仅供娱乐，切勿当真</span>
  </div>
</footer>

<div class="toast" id="toast">已复制</div>

<script src="quiz-data.js"></script>
<script>/*__JS__*/</script>
</body>
</html>
"""


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "dist" / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render(), encoding="utf-8")
    data_path = out.parent / DATA_FILE
    data_path.write_text(data_js(), encoding="utf-8")
    print(f"已生成 {out} （{len(QUESTIONS)} 题，{out.stat().st_size / 1024:.1f} KB）")
    print(f"已生成 {data_path} （{data_path.stat().st_size / 1024:.1f} KB）")


if __name__ == "__main__":
    main()
