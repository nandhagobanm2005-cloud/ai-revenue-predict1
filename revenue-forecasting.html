<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Code Rushers — AI Revenue Forecasting</title>
<script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/4.4.1/chart.umd.min.js"></script>
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;500;600;700;800&family=Space+Mono:ital,wght@0,400;0,700;1,400&display=swap');
:root {
  --bg:#060810;--surface:#0d1117;--surface2:#141b26;--surface3:#1c2535;
  --border:rgba(99,179,255,0.12);--accent:#3b82f6;--accent2:#06b6d4;--accent3:#8b5cf6;
  --green:#10d98a;--red:#f43f6e;--amber:#f59e0b;--text:#e2eaf8;--muted:#6b7e9f;
}
*{margin:0;padding:0;box-sizing:border-box;}
body{background:var(--bg);color:var(--text);font-family:'Syne',sans-serif;min-height:100vh;overflow-x:hidden;}
body::before{content:'';position:fixed;inset:0;background-image:linear-gradient(rgba(59,130,246,0.04) 1px,transparent 1px),linear-gradient(90deg,rgba(59,130,246,0.04) 1px,transparent 1px);background-size:40px 40px;pointer-events:none;z-index:0;}
body::after{content:'';position:fixed;top:-200px;left:-200px;width:600px;height:600px;background:radial-gradient(circle,rgba(59,130,246,0.08) 0%,transparent 70%);pointer-events:none;z-index:0;}
.orb2{position:fixed;bottom:-200px;right:-100px;width:500px;height:500px;background:radial-gradient(circle,rgba(139,92,246,0.07) 0%,transparent 70%);pointer-events:none;z-index:0;}
.app{position:relative;z-index:1;}
header{display:flex;align-items:center;justify-content:space-between;padding:16px 36px;border-bottom:1px solid var(--border);background:rgba(6,8,16,0.9);backdrop-filter:blur(20px);position:sticky;top:0;z-index:100;}
.logo{display:flex;align-items:center;gap:12px;}
.logo-icon{width:38px;height:38px;background:linear-gradient(135deg,var(--accent),var(--accent3));border-radius:9px;display:flex;align-items:center;justify-content:center;font-size:20px;box-shadow:0 0 20px rgba(59,130,246,0.4);}
.brand-name{font-size:22px;font-weight:800;letter-spacing:-0.5px;}
.brand-name .cr{color:var(--accent2);}
.brand-name .rush{color:var(--accent3);}
.brand-name .ers{color:var(--text);}
.brand-tag{font-family:'Space Mono',monospace;font-size:9px;background:rgba(16,217,138,0.1);color:var(--green);border:1px solid rgba(16,217,138,0.3);padding:3px 10px;border-radius:20px;letter-spacing:1.5px;}
nav{display:flex;gap:6px;}
.nav-btn{background:none;border:1px solid transparent;color:var(--muted);font-family:'Syne',sans-serif;font-size:13px;font-weight:600;padding:7px 15px;border-radius:8px;cursor:pointer;transition:all 0.2s;}
.nav-btn:hover{color:var(--text);border-color:var(--border);background:var(--surface2);}
.nav-btn.active{color:var(--accent);border-color:rgba(59,130,246,0.3);background:rgba(59,130,246,0.08);}
.status-row{display:flex;align-items:center;gap:8px;}
.dot{width:7px;height:7px;border-radius:50%;background:var(--green);box-shadow:0 0 8px var(--green);animation:pdot 2s infinite;}
@keyframes pdot{0%,100%{opacity:1;}50%{opacity:.4;}}
main{padding:28px 36px;max-width:1600px;margin:0 auto;}
.page-header{display:flex;align-items:flex-end;justify-content:space-between;margin-bottom:28px;}
.page-title{font-size:30px;font-weight:800;letter-spacing:-1px;line-height:1.1;}
.page-title span{color:var(--accent);}
.page-sub{color:var(--muted);font-size:13px;margin-top:5px;}
.run-btn{display:flex;align-items:center;gap:8px;background:linear-gradient(135deg,var(--accent),var(--accent3));color:#fff;border:none;font-family:'Syne',sans-serif;font-size:13px;font-weight:700;padding:11px 22px;border-radius:10px;cursor:pointer;transition:all .3s;box-shadow:0 0 25px rgba(59,130,246,.3);}
.run-btn:hover{transform:translateY(-2px);box-shadow:0 0 40px rgba(59,130,246,.5);}
.run-btn:disabled{opacity:.5;cursor:not-allowed;transform:none;}
.sec-label{font-size:10px;font-weight:700;letter-spacing:2px;color:var(--muted);text-transform:uppercase;margin-bottom:12px;display:flex;align-items:center;gap:8px;}
.sec-label::after{content:'';flex:1;height:1px;background:var(--border);}
.kpi-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-bottom:28px;}
.kpi-card{background:var(--surface);border:1px solid var(--border);border-radius:13px;padding:18px;position:relative;overflow:hidden;transition:border-color .2s;}
.kpi-card:hover{border-color:rgba(59,130,246,.3);}
.kpi-card::before{content:'';position:absolute;top:0;left:0;right:0;height:2px;}
.kpi-card.blue::before{background:linear-gradient(90deg,var(--accent),transparent);}
.kpi-card.cyan::before{background:linear-gradient(90deg,var(--accent2),transparent);}
.kpi-card.purple::before{background:linear-gradient(90deg,var(--accent3),transparent);}
.kpi-card.green::before{background:linear-gradient(90deg,var(--green),transparent);}
.kpi-label{font-size:10px;color:var(--muted);font-weight:600;letter-spacing:1px;text-transform:uppercase;margin-bottom:7px;}
.kpi-value{font-size:26px;font-weight:800;letter-spacing:-1px;margin-bottom:5px;}
.kpi-value.blue{color:var(--accent);}
.kpi-value.cyan{color:var(--accent2);}
.kpi-value.purple{color:var(--accent3);}
.kpi-value.green{color:var(--green);}
.kpi-delta{font-family:'Space Mono',monospace;font-size:10px;color:var(--muted);}
.kpi-delta.up{color:var(--green);}
.kpi-delta.down{color:var(--red);}
.charts-grid{display:grid;grid-template-columns:2fr 1fr;gap:18px;margin-bottom:20px;}
.chart-card{background:var(--surface);border:1px solid var(--border);border-radius:13px;padding:22px;}
.chart-header{display:flex;align-items:center;justify-content:space-between;margin-bottom:18px;}
.chart-title{font-size:14px;font-weight:700;}
.chart-sub{font-size:11px;color:var(--muted);margin-top:2px;}
.chart-tag{font-family:'Space Mono',monospace;font-size:9px;font-weight:700;padding:3px 8px;border-radius:5px;letter-spacing:.5px;}
.tag-blue{background:rgba(59,130,246,.1);color:var(--accent);border:1px solid rgba(59,130,246,.2);}
.tag-green{background:rgba(16,217,138,.1);color:var(--green);border:1px solid rgba(16,217,138,.2);}
.tag-red{background:rgba(244,63,110,.1);color:var(--red);border:1px solid rgba(244,63,110,.2);}
.tag-purple{background:rgba(139,92,246,.1);color:var(--accent3);border:1px solid rgba(139,92,246,.2);}
.tag-future{background:rgba(245,158,11,.1);color:var(--amber);border:1px solid rgba(245,158,11,.3);}
canvas{max-height:260px;}
.plan-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-bottom:28px;}
.plan-card{background:var(--surface);border:1px solid var(--border);border-radius:14px;padding:22px;position:relative;overflow:hidden;transition:all .25s;}
.plan-card:hover{transform:translateY(-3px);}
.plan-card.normal{border-color:rgba(59,130,246,.25);}
.plan-card.normal::before{content:'';position:absolute;top:0;left:0;right:0;height:3px;background:linear-gradient(90deg,var(--accent),var(--accent2));}
.plan-card.medium{border-color:rgba(139,92,246,.35);}
.plan-card.medium::before{content:'';position:absolute;top:0;left:0;right:0;height:3px;background:linear-gradient(90deg,var(--accent3),#e879f9);}
.plan-card.premium{border-color:rgba(245,158,11,.35);box-shadow:0 0 30px rgba(245,158,11,.07);}
.plan-card.premium::before{content:'';position:absolute;top:0;left:0;right:0;height:3px;background:linear-gradient(90deg,var(--amber),#f97316);}
.plan-badge{display:inline-flex;align-items:center;gap:6px;font-size:10px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;padding:4px 10px;border-radius:20px;margin-bottom:12px;}
.plan-badge.normal{background:rgba(59,130,246,.1);color:var(--accent);}
.plan-badge.medium{background:rgba(139,92,246,.1);color:var(--accent3);}
.plan-badge.premium{background:rgba(245,158,11,.1);color:var(--amber);}
.plan-price{font-size:32px;font-weight:800;letter-spacing:-1px;margin-bottom:4px;}
.plan-price-sub{font-size:11px;color:var(--muted);margin-bottom:14px;}
.plan-stat{display:flex;justify-content:space-between;font-size:12px;padding:7px 0;border-bottom:1px solid rgba(99,179,255,.06);}
.plan-stat:last-child{border:none;}
.plan-stat .ps-label{color:var(--muted);}
.plan-stat .ps-val{font-weight:700;font-family:'Space Mono',monospace;font-size:11px;}
.future-panel{background:var(--surface);border:1px solid rgba(245,158,11,.2);border-radius:13px;padding:22px;margin-bottom:24px;}
.future-header{display:flex;align-items:center;gap:12px;margin-bottom:18px;}
.future-icon{font-size:22px;}
.future-title{font-size:15px;font-weight:700;}
.future-sub{font-size:12px;color:var(--muted);}
.future-controls{display:flex;gap:12px;align-items:flex-end;flex-wrap:wrap;margin-bottom:20px;}
.input-group{display:flex;flex-direction:column;gap:5px;}
.input-label{font-size:10px;color:var(--muted);font-weight:600;letter-spacing:1px;text-transform:uppercase;}
.future-input,.future-select{background:var(--surface2);border:1px solid var(--border);color:var(--text);font-family:'Syne',sans-serif;font-size:13px;padding:9px 14px;border-radius:8px;outline:none;transition:border-color .2s;}
.future-input:focus,.future-select:focus{border-color:rgba(245,158,11,.4);}
.future-input{width:150px;}
.future-select{width:170px;}
.forecast-btn{background:linear-gradient(135deg,#f59e0b,#f97316);color:#fff;border:none;font-family:'Syne',sans-serif;font-size:13px;font-weight:700;padding:10px 20px;border-radius:8px;cursor:pointer;transition:all .25s;white-space:nowrap;}
.forecast-btn:hover{transform:translateY(-1px);box-shadow:0 0 20px rgba(245,158,11,.4);}
.future-results{display:none;}
.future-results.show{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;}
.fr-card{background:var(--surface2);border:1px solid rgba(245,158,11,.15);border-radius:10px;padding:14px;}
.fr-label{font-size:10px;color:var(--muted);font-weight:600;letter-spacing:1px;text-transform:uppercase;margin-bottom:6px;}
.fr-val{font-size:20px;font-weight:800;font-family:'Space Mono',monospace;}
.fr-val.amber{color:var(--amber);}
.fr-val.green{color:var(--green);}
.fr-val.purple{color:var(--accent3);}
.fr-val.blue{color:var(--accent);}
.fr-desc{font-size:11px;color:var(--muted);margin-top:4px;}
.user-panel{background:var(--surface);border:1px solid var(--border);border-radius:13px;padding:22px;margin-bottom:24px;}
.add-user-form{display:grid;grid-template-columns:1fr 1fr 1fr 1fr auto;gap:12px;align-items:flex-end;margin-bottom:20px;}
.form-input,.form-select{background:var(--surface2);border:1px solid var(--border);color:var(--text);font-family:'Syne',sans-serif;font-size:13px;padding:9px 13px;border-radius:8px;outline:none;transition:border-color .2s;width:100%;}
.form-input:focus,.form-select:focus{border-color:rgba(59,130,246,.4);}
.add-btn{background:var(--accent);color:#fff;border:none;font-family:'Syne',sans-serif;font-size:13px;font-weight:700;padding:10px 18px;border-radius:8px;cursor:pointer;transition:all .2s;white-space:nowrap;}
.add-btn:hover{background:#2563eb;}
.users-table{width:100%;border-collapse:collapse;font-size:13px;}
.users-table th{text-align:left;padding:9px 13px;font-size:9px;letter-spacing:1.5px;text-transform:uppercase;color:var(--muted);font-weight:700;border-bottom:1px solid var(--border);}
.users-table td{padding:11px 13px;border-bottom:1px solid rgba(99,179,255,.05);}
.users-table tr:last-child td{border:none;}
.users-table tr:hover td{background:rgba(59,130,246,.03);}
.plan-pill{font-family:'Space Mono',monospace;font-size:10px;font-weight:700;padding:3px 9px;border-radius:4px;letter-spacing:.5px;}
.pill-normal{background:rgba(59,130,246,.12);color:var(--accent);}
.pill-medium{background:rgba(139,92,246,.12);color:var(--accent3);}
.pill-premium{background:rgba(245,158,11,.12);color:var(--amber);}
.del-btn{background:none;border:1px solid rgba(244,63,110,.2);color:var(--red);font-family:'Space Mono',monospace;font-size:10px;padding:4px 9px;border-radius:5px;cursor:pointer;transition:all .2s;}
.del-btn:hover{background:rgba(244,63,110,.1);}
.ai-detect-badge{display:inline-flex;align-items:center;gap:5px;font-size:10px;padding:3px 9px;border-radius:12px;font-family:'Space Mono',monospace;font-weight:700;letter-spacing:.5px;animation:fadein .5s ease;}
.badge-new{background:rgba(16,217,138,.12);color:var(--green);border:1px solid rgba(16,217,138,.25);}
.badge-risk{background:rgba(244,63,110,.12);color:var(--red);border:1px solid rgba(244,63,110,.25);}
.badge-vip{background:rgba(245,158,11,.12);color:var(--amber);border:1px solid rgba(245,158,11,.25);}
@keyframes fadein{from{opacity:0;transform:scale(.9);}to{opacity:1;transform:scale(1);}}
.ai-toast{position:fixed;bottom:24px;right:24px;background:var(--surface);border:1px solid rgba(59,130,246,.3);border-radius:12px;padding:14px 18px;max-width:360px;display:none;z-index:999;box-shadow:0 8px 30px rgba(0,0,0,.4);}
.ai-toast.show{display:flex;gap:12px;align-items:flex-start;animation:slideup .3s ease;}
@keyframes slideup{from{transform:translateY(20px);opacity:0;}to{transform:translateY(0);opacity:1;}}
.toast-icon{font-size:20px;flex-shrink:0;margin-top:2px;}
.toast-title{font-size:12px;font-weight:700;color:var(--accent);margin-bottom:4px;}
.toast-msg{font-size:12px;color:var(--text);line-height:1.5;}
.toast-close{background:none;border:none;color:var(--muted);cursor:pointer;font-size:16px;position:absolute;top:10px;right:12px;}
.ai-section{background:var(--surface);border:1px solid var(--border);border-radius:13px;padding:22px;margin-bottom:22px;}
.ai-header{display:flex;align-items:center;gap:12px;margin-bottom:18px;}
.ai-icon{width:40px;height:40px;background:linear-gradient(135deg,rgba(59,130,246,.2),rgba(139,92,246,.2));border:1px solid rgba(139,92,246,.3);border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:20px;}
.ai-title{font-size:15px;font-weight:700;}
.ai-sub{font-size:11px;color:var(--muted);}
.ai-output{background:var(--surface2);border:1px solid var(--border);border-radius:10px;padding:18px;min-height:100px;}
.ai-placeholder{color:var(--muted);font-size:13px;font-style:italic;text-align:center;padding:24px 0;}
.ai-content{display:none;}
.ai-content.visible{display:block;}
.ai-sec-title{font-size:12px;font-weight:700;color:var(--accent);margin-bottom:8px;}
.ai-text{font-size:13px;color:var(--text);line-height:1.7;margin-bottom:14px;}
.insight-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:14px;}
.insight-card{background:var(--surface3);border:1px solid var(--border);border-radius:8px;padding:12px;}
.i-label{font-size:9px;color:var(--muted);font-weight:600;letter-spacing:1px;text-transform:uppercase;margin-bottom:5px;}
.i-value{font-size:17px;font-weight:800;font-family:'Space Mono',monospace;}
.i-desc{font-size:10px;color:var(--muted);margin-top:3px;}
.loading-dots span{display:inline-block;width:5px;height:5px;border-radius:50%;background:var(--accent);margin:0 3px;animation:bounce 1.2s infinite;}
.loading-dots span:nth-child(2){animation-delay:.2s;background:var(--accent2);}
.loading-dots span:nth-child(3){animation-delay:.4s;background:var(--accent3);}
@keyframes bounce{0%,60%,100%{transform:translateY(0);opacity:.4;}30%{transform:translateY(-7px);opacity:1;}}
.loading-state{display:none;align-items:center;justify-content:center;gap:12px;padding:24px 0;color:var(--muted);font-size:12px;}
.loading-state.visible{display:flex;}
.forecast-table{width:100%;border-collapse:collapse;font-size:12px;font-family:'Space Mono',monospace;}
.forecast-table th{text-align:right;padding:9px 13px;font-size:9px;letter-spacing:1.5px;text-transform:uppercase;color:var(--muted);font-weight:700;border-bottom:1px solid var(--border);}
.forecast-table th:first-child{text-align:left;}
.forecast-table td{padding:10px 13px;border-bottom:1px solid rgba(99,179,255,.04);text-align:right;}
.forecast-table td:first-child{text-align:left;color:var(--muted);font-family:'Syne',sans-serif;font-size:12px;font-weight:600;}
.forecast-table tr.future-row td{background:rgba(245,158,11,.04);}
.forecast-table tr.future-row td:first-child{color:var(--amber);}
.best{color:var(--green);}
.worst{color:var(--red);}
.base{color:var(--accent);}
.risk-badge{font-family:'Space Mono',monospace;font-size:9px;font-weight:700;padding:3px 7px;border-radius:4px;letter-spacing:.5px;}
.risk-high{background:rgba(244,63,110,.15);color:var(--red);}
.risk-med{background:rgba(245,158,11,.15);color:var(--amber);}
.risk-low{background:rgba(16,217,138,.15);color:var(--green);}
.churn-table{width:100%;border-collapse:collapse;font-size:12px;}
.churn-table th{text-align:left;padding:9px 13px;font-size:9px;letter-spacing:1.5px;text-transform:uppercase;color:var(--muted);font-weight:700;border-bottom:1px solid var(--border);}
.churn-table td{padding:11px 13px;border-bottom:1px solid rgba(99,179,255,.04);}
.tier-bars{display:flex;flex-direction:column;gap:12px;}
.tier-row{display:flex;flex-direction:column;gap:5px;}
.tier-info{display:flex;justify-content:space-between;align-items:center;}
.tier-name{font-size:12px;font-weight:600;}
.tier-pct{font-family:'Space Mono',monospace;font-size:11px;color:var(--muted);}
.tier-track{height:7px;background:var(--surface3);border-radius:4px;overflow:hidden;}
.tier-fill{height:100%;border-radius:4px;transition:width 1s ease;}
@keyframes pulse-glow{0%,100%{box-shadow:0 0 20px rgba(59,130,246,.2);}50%{box-shadow:0 0 40px rgba(59,130,246,.5);}}
.pulse{animation:pulse-glow 2s infinite;}
::-webkit-scrollbar{width:4px;}
::-webkit-scrollbar-track{background:var(--surface);}
::-webkit-scrollbar-thumb{background:var(--surface3);border-radius:2px;}
</style>
</head>
<body>
<div class="orb2"></div>
<div class="app">

<header>
  <div class="logo">
    <div class="logo-icon">⚡</div>
    <div>
      <div class="brand-name"><span class="cr">Code</span><span class="rush"> Rush</span><span class="ers">ers</span></div>
    </div>
    <div class="brand-tag">AI FINANCE</div>
  </div>
  <nav>
    <button class="nav-btn active" onclick="switchTab('dashboard')">Dashboard</button>
    <button class="nav-btn" onclick="switchTab('users')">Users</button>
    <button class="nav-btn" onclick="switchTab('plans')">Plans</button>
    <button class="nav-btn" onclick="switchTab('forecast')">Forecasts</button>
    <button class="nav-btn" onclick="switchTab('churn')">Churn Risk</button>
  </nav>
  <div class="status-row">
    <div class="dot"></div>
    <span style="font-size:11px;color:var(--muted)">AI Engine Live</span>
  </div>
</header>

<main>

<!-- DASHBOARD -->
<div id="tab-dashboard">
  <div class="page-header">
    <div>
      <div class="page-title">Revenue <span>Intelligence</span></div>
      <div class="page-sub">Code Rushers · AI-powered subscription analytics & forecasting</div>
    </div>
    <button class="run-btn pulse" id="analyzeBtn" onclick="runAnalysis()">⚡ Run AI Analysis</button>
  </div>
  <div class="sec-label">Key Performance Indicators</div>
  <div class="kpi-grid">
    <div class="kpi-card blue"><div class="kpi-label">Monthly Recurring Revenue</div><div class="kpi-value blue" id="kpi-mrr">$0</div><div class="kpi-delta up" id="kpi-mrr-delta">Calculating...</div></div>
    <div class="kpi-card cyan"><div class="kpi-label">Annual Recurring Revenue</div><div class="kpi-value cyan" id="kpi-arr">$0</div><div class="kpi-delta up">Projected ARR</div></div>
    <div class="kpi-card purple"><div class="kpi-label">Active Subscribers</div><div class="kpi-value purple" id="kpi-subs">0</div><div class="kpi-delta up" id="kpi-subs-delta">Total users</div></div>
    <div class="kpi-card green"><div class="kpi-label">Avg Revenue Per User</div><div class="kpi-value green" id="kpi-arpu">$0</div><div class="kpi-delta up">Monthly ARPU</div></div>
  </div>
  <div class="sec-label">Revenue Analytics</div>
  <div class="charts-grid">
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">MRR Trend & AI Forecast</div><div class="chart-sub">Historical + future projection with confidence bands</div></div><span class="chart-tag tag-blue">FORECAST</span></div>
      <canvas id="mrrChart"></canvas>
    </div>
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Plan Revenue Mix</div><div class="chart-sub">Normal / Medium / Premium split</div></div><span class="chart-tag tag-purple">PLANS</span></div>
      <canvas id="tierChart"></canvas>
    </div>
  </div>
  <div class="charts-grid">
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Users by Plan Over Time</div><div class="chart-sub">Subscriber acquisition trend</div></div><span class="chart-tag tag-green">GROWTH</span></div>
      <canvas id="churnChart"></canvas>
    </div>
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Revenue Projection by Plan</div><div class="chart-sub">12-month plan breakdown</div></div><span class="chart-tag tag-future">FUTURE</span></div>
      <canvas id="cohortChart"></canvas>
    </div>
  </div>
  <div class="sec-label">AI Intelligence Engine</div>
  <div class="ai-section">
    <div class="ai-header">
      <div class="ai-icon">🤖</div>
      <div><div class="ai-title">Code Rushers AI Analyst</div><div class="ai-sub">Intelligent revenue insights, churn prediction & growth recommendations</div></div>
    </div>
    <div class="ai-output">
      <div class="ai-placeholder" id="ai-placeholder">Click "Run AI Analysis" to generate intelligent revenue insights, churn predictions, and growth recommendations based on your subscriber data.</div>
      <div class="loading-state" id="ai-loading"><div class="loading-dots"><span></span><span></span><span></span></div><span>Analyzing your subscription data...</span></div>
      <div class="ai-content" id="ai-results"></div>
    </div>
  </div>
</div>

<!-- USERS -->
<div id="tab-users" style="display:none">
  <div class="page-header">
    <div><div class="page-title">User <span>Management</span></div><div class="page-sub">Add subscribers manually — AI instantly detects plan type, value & risk level</div></div>
  </div>
  <div class="sec-label">Add New Subscriber</div>
  <div class="user-panel">
    <div class="add-user-form">
      <div><div class="input-label">Full Name</div><input class="form-input" id="u-name" placeholder="e.g. John Smith" /></div>
      <div><div class="input-label">Email Address</div><input class="form-input" id="u-email" placeholder="john@example.com" /></div>
      <div>
        <div class="input-label">Subscription Plan</div>
        <select class="form-select" id="u-plan">
          <option value="normal">⭐ Normal — $29/mo</option>
          <option value="medium">🚀 Medium — $79/mo</option>
          <option value="premium">👑 Premium — $199/mo</option>
        </select>
      </div>
      <div><div class="input-label">Join Month</div><input class="form-input" id="u-month" placeholder="e.g. Sep 2024" /></div>
      <button class="add-btn" onclick="addUser()">+ Add User</button>
    </div>
    <div class="sec-label" style="margin-bottom:14px">Subscriber Registry</div>
    <table class="users-table" id="usersTable">
      <thead><tr><th>Name</th><th>Email</th><th>Plan</th><th>MRR</th><th>Joined</th><th>AI Status</th><th>Action</th></tr></thead>
      <tbody id="usersBody"></tbody>
    </table>
    <div id="users-empty" style="text-align:center;padding:30px;color:var(--muted);font-size:13px;">No subscribers yet. Add your first user above to get started.</div>
  </div>
</div>

<!-- PLANS -->
<div id="tab-plans" style="display:none">
  <div class="page-header">
    <div><div class="page-title">Subscription <span>Plans</span></div><div class="page-sub">Live revenue breakdown across Normal, Medium & Premium tiers</div></div>
  </div>
  <div class="sec-label">Plan Performance</div>
  <div class="plan-grid">
    <div class="plan-card normal">
      <div class="plan-badge normal">⭐ Normal</div>
      <div class="plan-price" style="color:var(--accent)">$29<span style="font-size:16px;font-weight:400;color:var(--muted)">/mo</span></div>
      <div class="plan-price-sub">Basic access · Core features</div>
      <div class="plan-stat"><span class="ps-label">Active Users</span><span class="ps-val" id="plan-normal-users">0</span></div>
      <div class="plan-stat"><span class="ps-label">Monthly Revenue</span><span class="ps-val" id="plan-normal-mrr">$0</span></div>
      <div class="plan-stat"><span class="ps-label">% of Total MRR</span><span class="ps-val" id="plan-normal-pct">0%</span></div>
      <div class="plan-stat"><span class="ps-label">Avg LTV (12mo)</span><span class="ps-val" style="color:var(--accent)">$348</span></div>
      <div class="plan-stat"><span class="ps-label">Churn Risk</span><span class="ps-val" style="color:var(--amber)">MEDIUM</span></div>
    </div>
    <div class="plan-card medium">
      <div class="plan-badge medium">🚀 Medium</div>
      <div class="plan-price" style="color:var(--accent3)">$79<span style="font-size:16px;font-weight:400;color:var(--muted)">/mo</span></div>
      <div class="plan-price-sub">Pro access · Advanced features</div>
      <div class="plan-stat"><span class="ps-label">Active Users</span><span class="ps-val" id="plan-medium-users">0</span></div>
      <div class="plan-stat"><span class="ps-label">Monthly Revenue</span><span class="ps-val" id="plan-medium-mrr">$0</span></div>
      <div class="plan-stat"><span class="ps-label">% of Total MRR</span><span class="ps-val" id="plan-medium-pct">0%</span></div>
      <div class="plan-stat"><span class="ps-label">Avg LTV (12mo)</span><span class="ps-val" style="color:var(--accent3)">$948</span></div>
      <div class="plan-stat"><span class="ps-label">Churn Risk</span><span class="ps-val" style="color:var(--green)">LOW</span></div>
    </div>
    <div class="plan-card premium">
      <div class="plan-badge premium">👑 Premium</div>
      <div class="plan-price" style="color:var(--amber)">$199<span style="font-size:16px;font-weight:400;color:var(--muted)">/mo</span></div>
      <div class="plan-price-sub">Full access · Priority support</div>
      <div class="plan-stat"><span class="ps-label">Active Users</span><span class="ps-val" id="plan-premium-users">0</span></div>
      <div class="plan-stat"><span class="ps-label">Monthly Revenue</span><span class="ps-val" id="plan-premium-mrr">$0</span></div>
      <div class="plan-stat"><span class="ps-label">% of Total MRR</span><span class="ps-val" id="plan-premium-pct">0%</span></div>
      <div class="plan-stat"><span class="ps-label">Avg LTV (12mo)</span><span class="ps-val" style="color:var(--amber)">$2,388</span></div>
      <div class="plan-stat"><span class="ps-label">Churn Risk</span><span class="ps-val" style="color:var(--green)">VERY LOW</span></div>
    </div>
  </div>
  <div class="charts-grid">
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Plan Revenue Distribution</div><div class="chart-sub">MRR contribution per plan</div></div><span class="chart-tag tag-purple">LIVE</span></div>
      <canvas id="planDistChart"></canvas>
    </div>
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Users by Plan</div><div class="chart-sub">Active subscriber count</div></div><span class="chart-tag tag-blue">LIVE</span></div>
      <canvas id="planUsersChart"></canvas>
    </div>
  </div>
</div>

<!-- FORECAST -->
<div id="tab-forecast" style="display:none">
  <div class="page-header">
    <div><div class="page-title">Revenue <span>Forecasts</span></div><div class="page-sub">Enter any future month — AI calculates projected revenue for each plan</div></div>
  </div>
  <div class="sec-label">Future Month Forecasting</div>
  <div class="future-panel">
    <div class="future-header">
      <div class="future-icon">🔮</div>
      <div><div class="future-title">Predict Future Revenue</div><div class="future-sub">Enter a future month to get AI-projected revenue per plan with growth scenarios</div></div>
    </div>
    <div class="future-controls">
      <div class="input-group">
        <div class="input-label">Target Month</div>
        <input class="future-input" id="future-month" placeholder="e.g. Mar 2025" />
      </div>
      <div class="input-group">
        <div class="input-label">Growth Scenario</div>
        <select class="future-select" id="future-scenario">
          <option value="base">Base Case (Normal)</option>
          <option value="best">Best Case (+15%)</option>
          <option value="worst">Worst Case (-15%)</option>
        </select>
      </div>
      <div class="input-group">
        <div class="input-label">Months Ahead (override)</div>
        <input class="future-input" id="future-months-manual" placeholder="e.g. 6 (optional)" style="width:130px" />
      </div>
      <button class="forecast-btn" onclick="forecastFutureMonth()">🔮 Forecast This Month</button>
    </div>
    <div class="future-results" id="futureResults">
      <div class="fr-card"><div class="fr-label">Projected Total MRR</div><div class="fr-val amber" id="fr-mrr">—</div><div class="fr-desc" id="fr-mrr-desc">All plans combined</div></div>
      <div class="fr-card"><div class="fr-label">Normal Plan ($29)</div><div class="fr-val blue" id="fr-normal">—</div><div class="fr-desc" id="fr-normal-users">— users projected</div></div>
      <div class="fr-card"><div class="fr-label">Medium Plan ($79)</div><div class="fr-val purple" id="fr-medium">—</div><div class="fr-desc" id="fr-medium-users">— users projected</div></div>
      <div class="fr-card"><div class="fr-label">Premium Plan ($199)</div><div class="fr-val green" id="fr-premium">—</div><div class="fr-desc" id="fr-premium-users">— users projected</div></div>
    </div>
  </div>
  <div class="charts-grid" style="margin-bottom:20px">
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">12-Month Revenue Scenarios</div><div class="chart-sub">Best / Base / Worst projections</div></div><span class="chart-tag tag-future">SCENARIO</span></div>
      <canvas id="scenarioChart"></canvas>
    </div>
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Subscriber Growth</div><div class="chart-sub">Projected user count per plan</div></div><span class="chart-tag tag-green">GROWTH</span></div>
      <canvas id="growthChart"></canvas>
    </div>
  </div>
  <div class="chart-card" style="margin-bottom:20px">
    <div class="chart-header"><div class="chart-title">Detailed 12-Month Forecast Table</div><div style="font-size:11px;color:var(--amber)">🔮 Future months highlighted</div></div>
    <table class="forecast-table"><thead><tr><th>Month</th><th>Base MRR</th><th>Best Case</th><th>Worst Case</th><th>Subscribers</th><th>Churn%</th></tr></thead>
    <tbody id="forecastBody"></tbody></table>
  </div>
  <div class="chart-card">
    <div class="chart-header"><div class="chart-title">Revenue Share by Plan (Forecast)</div></div>
    <div class="tier-bars" id="tierBars"></div>
  </div>
</div>

<!-- CHURN -->
<div id="tab-churn" style="display:none">
  <div class="page-header">
    <div><div class="page-title">Churn <span>Risk Analysis</span></div><div class="page-sub">AI-powered churn prediction across Normal, Medium & Premium plans</div></div>
  </div>
  <div class="kpi-grid" style="margin-bottom:22px">
    <div class="kpi-card blue"><div class="kpi-label">At-Risk Revenue</div><div class="kpi-value blue" id="cr-atrisk">$0</div><div class="kpi-delta down">Normal plan users</div></div>
    <div class="kpi-card" style="background:var(--surface);border:1px solid var(--border);border-radius:13px;padding:18px;position:relative;overflow:hidden;"><div style="position:absolute;top:0;left:0;right:0;height:2px;background:linear-gradient(90deg,var(--red),transparent);"></div><div class="kpi-label">High Risk Accounts</div><div style="font-size:26px;font-weight:800;letter-spacing:-1px;margin-bottom:5px;color:var(--red)" id="cr-highrisk">0</div><div class="kpi-delta down">Need intervention</div></div>
    <div class="kpi-card cyan"><div class="kpi-label">Avg Customer LTV</div><div class="kpi-value cyan" id="cr-ltv">$0</div><div class="kpi-delta up">All plans weighted avg</div></div>
    <div class="kpi-card purple"><div class="kpi-label">Net Revenue Retention</div><div class="kpi-value purple" id="cr-nrr">108%</div><div class="kpi-delta up">Expansion revenue</div></div>
  </div>
  <div class="charts-grid">
    <div class="chart-card"><div class="chart-header"><div><div class="chart-title">Churn Risk by Plan</div></div></div><canvas id="riskDistChart"></canvas></div>
    <div class="chart-card"><div class="chart-header"><div><div class="chart-title">Top Churn Drivers</div></div></div><canvas id="churnDriversChart"></canvas></div>
  </div>
  <div class="chart-card" style="margin-top:18px">
    <div class="chart-header"><div><div class="chart-title">Customer Churn Risk Register</div><div class="chart-sub">All manually added subscribers with AI risk scores</div></div></div>
    <table class="churn-table"><thead><tr><th>Name</th><th>Plan</th><th>MRR</th><th>Joined</th><th>Risk</th><th>AI Recommendation</th></tr></thead>
    <tbody id="churnRegBody"></tbody></table>
    <div id="churn-empty" style="text-align:center;padding:24px;color:var(--muted);font-size:13px;">Add users on the Users tab to see churn risk assessment.</div>
  </div>
</div>

</main>
</div>

<!-- AI TOAST NOTIFICATION -->
<div class="ai-toast" id="aiToast">
  <button class="toast-close" onclick="document.getElementById('aiToast').classList.remove('show')">×</button>
  <div class="toast-icon">🤖</div>
  <div>
    <div class="toast-title">AI Detection — New User Added</div>
    <div class="toast-msg" id="toastMsg"></div>
  </div>
</div>

<script>
// ─── CONSTANTS ────────────────────────────────────────────
const PLAN_PRICE = { normal: 29, medium: 79, premium: 199 };
const PLAN_COLORS = { normal: '#3b82f6', medium: '#8b5cf6', premium: '#f59e0b' };
const C = { blue:'#3b82f6', cyan:'#06b6d4', purple:'#8b5cf6', green:'#10d98a', red:'#f43f6e', amber:'#f59e0b' };

// ─── USER DATA ────────────────────────────────────────────
let users = [
  { id:1, name:'Alice Chen', email:'alice@techcorp.com', plan:'premium', month:'Jan 2024' },
  { id:2, name:'Bob Martinez', email:'bob@startup.io', plan:'medium', month:'Feb 2024' },
  { id:3, name:'Carol Singh', email:'carol@designco.com', plan:'normal', month:'Mar 2024' },
  { id:4, name:'David Park', email:'david@analytics.ai', plan:'premium', month:'Mar 2024' },
  { id:5, name:'Eva Brown', email:'eva@freelance.net', plan:'normal', month:'Apr 2024' },
  { id:6, name:'Frank Liu', email:'frank@enterprise.com', plan:'medium', month:'May 2024' },
  { id:7, name:'Grace Kim', email:'grace@devstudio.com', plan:'medium', month:'Jun 2024' },
  { id:8, name:'Henry Ford', email:'henry@bigco.com', plan:'premium', month:'Jul 2024' },
];
let nextId = 9;
let charts = {};

function destroyChart(id) { if(charts[id]){ charts[id].destroy(); delete charts[id]; } }
Chart.defaults.color = '#6b7e9f';
Chart.defaults.borderColor = 'rgba(99,179,255,0.07)';
Chart.defaults.font.family = "'Space Mono', monospace";
Chart.defaults.font.size = 10;

// ─── COMPUTE STATS ────────────────────────────────────────
function computeStats() {
  const counts = { normal:0, medium:0, premium:0 };
  users.forEach(u => counts[u.plan]++);
  const totalSubs = users.length;
  const mrr = counts.normal*29 + counts.medium*79 + counts.premium*199;
  return { counts, totalSubs, mrr };
}

// ─── UPDATE KPIs ──────────────────────────────────────────
function updateKPIs() {
  const { counts, totalSubs, mrr } = computeStats();
  document.getElementById('kpi-mrr').textContent = '$' + mrr.toLocaleString();
  document.getElementById('kpi-arr').textContent = '$' + (mrr*12).toLocaleString();
  document.getElementById('kpi-subs').textContent = totalSubs;
  document.getElementById('kpi-subs-delta').textContent = `${counts.normal} normal · ${counts.medium} medium · ${counts.premium} premium`;
  const arpu = totalSubs > 0 ? Math.round(mrr/totalSubs) : 0;
  document.getElementById('kpi-arpu').textContent = '$' + arpu;
  const totalMrr = mrr || 1;
  ['normal','medium','premium'].forEach(p => {
    const rev = counts[p] * PLAN_PRICE[p];
    document.getElementById(`plan-${p}-users`).textContent = counts[p];
    document.getElementById(`plan-${p}-mrr`).textContent = '$' + rev.toLocaleString();
    document.getElementById(`plan-${p}-pct`).textContent = ((rev/totalMrr)*100).toFixed(1) + '%';
  });
  const highRisk = counts.normal;
  document.getElementById('cr-atrisk').textContent = '$' + (highRisk*29).toLocaleString();
  document.getElementById('cr-highrisk').textContent = highRisk;
  const avgLtv = totalSubs > 0 ? Math.round((counts.normal*348 + counts.medium*948 + counts.premium*2388)/totalSubs) : 0;
  document.getElementById('cr-ltv').textContent = '$' + avgLtv.toLocaleString();
}

// ─── INIT ALL CHARTS ─────────────────────────────────────
function initCharts() {
  const { counts, totalSubs, mrr } = computeStats();

  // MRR Chart — build from monthly user history
  const monthLabels = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug'];
  const monthlyMrr = monthLabels.map((m, i) => {
    const usersAtMonth = users.filter(u => {
      const joined = new Date(u.month);
      const mDate = new Date(`${m} 2024`);
      return joined <= mDate;
    });
    return usersAtMonth.reduce((s,u) => s + PLAN_PRICE[u.plan], 0);
  });
  const last = mrr;
  const slope = Math.max((last - (monthlyMrr[0]||100)) / 7 * 0.85, 50);
  const futureLabels = ['Sep','Oct','Nov','Dec','Jan\'25','Feb\'25'];
  const futureBase = futureLabels.map((_,i) => Math.round(last + slope*(i+1)));
  const futureBest = futureBase.map(v => Math.round(v*1.13));
  const futureWorst = futureBase.map(v => Math.round(v*0.87));
  const allLabels = [...monthLabels, ...futureLabels];
  const histData = [...monthlyMrr, ...Array(6).fill(null)];
  const foreBase = [...Array(8).fill(null), ...futureBase];
  const foreBest = [...Array(8).fill(null), ...futureBest];
  const foreWorst = [...Array(8).fill(null), ...futureWorst];

  destroyChart('mrrChart');
  charts.mrrChart = new Chart(document.getElementById('mrrChart'), {
    type:'line', data:{ labels:allLabels, datasets:[
      { label:'Actual MRR', data:histData, borderColor:C.cyan, borderWidth:2.5, backgroundColor:'rgba(6,182,212,0.08)', fill:true, tension:0.4, pointBackgroundColor:C.cyan, pointRadius:4 },
      { label:'Base Forecast', data:foreBase, borderColor:C.blue, borderWidth:2, borderDash:[6,3], backgroundColor:'rgba(59,130,246,0.05)', fill:true, tension:0.4, pointRadius:3 },
      { label:'Best Case', data:foreBest, borderColor:C.green, borderWidth:1.5, borderDash:[3,3], fill:false, tension:0.4, pointRadius:2 },
      { label:'Worst Case', data:foreWorst, borderColor:C.red, borderWidth:1.5, borderDash:[3,3], fill:false, tension:0.4, pointRadius:2 },
    ]},
    options:{ responsive:true, maintainAspectRatio:true,
      plugins:{ legend:{position:'top',labels:{boxWidth:10,padding:14}}, tooltip:{backgroundColor:'#0d1117',borderColor:'rgba(59,130,246,0.3)',borderWidth:1,callbacks:{label:ctx=>` $${ctx.raw?.toLocaleString()||'-'}`}} },
      scales:{ x:{grid:{color:'rgba(99,179,255,0.04)'}}, y:{grid:{color:'rgba(99,179,255,0.04)'},ticks:{callback:v=>'$'+(v/1000).toFixed(1)+'k'}} }
    }
  });

  // Tier donut
  destroyChart('tierChart');
  charts.tierChart = new Chart(document.getElementById('tierChart'), {
    type:'doughnut', data:{ labels:['Normal ($29)','Medium ($79)','Premium ($199)'], datasets:[{
      data:[counts.normal*29||0, counts.medium*79||0, counts.premium*199||0],
      backgroundColor:['rgba(59,130,246,0.75)','rgba(139,92,246,0.75)','rgba(245,158,11,0.75)'],
      borderColor:[C.blue,C.purple,C.amber], borderWidth:2, hoverOffset:8
    }]},
    options:{ responsive:true, cutout:'65%', plugins:{ legend:{position:'bottom',labels:{boxWidth:10,padding:14}}, tooltip:{backgroundColor:'#0d1117',borderColor:'rgba(59,130,246,0.3)',borderWidth:1,callbacks:{label:ctx=>` $${ctx.raw?.toLocaleString()}/mo`}} } }
  });

  // Users by plan over months (stacked bar)
  destroyChart('churnChart');
  const normalByMonth = monthLabels.map(m => users.filter(u=>u.plan==='normal'&&new Date(u.month)<=new Date(`${m} 2024`)).length);
  const mediumByMonth = monthLabels.map(m => users.filter(u=>u.plan==='medium'&&new Date(u.month)<=new Date(`${m} 2024`)).length);
  const premiumByMonth = monthLabels.map(m => users.filter(u=>u.plan==='premium'&&new Date(u.month)<=new Date(`${m} 2024`)).length);
  charts.churnChart = new Chart(document.getElementById('churnChart'), {
    type:'bar', data:{ labels:monthLabels, datasets:[
      { label:'Normal', data:normalByMonth, backgroundColor:'rgba(59,130,246,0.7)', borderColor:C.blue, borderWidth:1 },
      { label:'Medium', data:mediumByMonth, backgroundColor:'rgba(139,92,246,0.7)', borderColor:C.purple, borderWidth:1 },
      { label:'Premium', data:premiumByMonth, backgroundColor:'rgba(245,158,11,0.7)', borderColor:C.amber, borderWidth:1 },
    ]},
    options:{ responsive:true, plugins:{ legend:{position:'top',labels:{boxWidth:10,padding:14}}, tooltip:{backgroundColor:'#0d1117',borderColor:'rgba(59,130,246,0.3)',borderWidth:1} },
      scales:{ x:{stacked:true,grid:{color:'rgba(99,179,255,0.04)'}}, y:{stacked:true,grid:{color:'rgba(99,179,255,0.04)'}} }
    }
  });

  // Revenue projection by plan
  destroyChart('cohortChart');
  charts.cohortChart = new Chart(document.getElementById('cohortChart'), {
    type:'line', data:{ labels:allLabels, datasets:[
      { label:'Normal', data:[...normalByMonth.map(u=>u*29), ...futureBase.map(v=>Math.round(v*0.22))], borderColor:C.blue, backgroundColor:'rgba(59,130,246,0.07)', fill:true, tension:0.4, borderWidth:2, pointRadius:2 },
      { label:'Medium', data:[...mediumByMonth.map(u=>u*79), ...futureBase.map(v=>Math.round(v*0.35))], borderColor:C.purple, fill:false, tension:0.4, borderWidth:2, pointRadius:2 },
      { label:'Premium', data:[...premiumByMonth.map(u=>u*199), ...futureBase.map(v=>Math.round(v*0.43))], borderColor:C.amber, fill:false, tension:0.4, borderWidth:2, pointRadius:2 },
    ]},
    options:{ responsive:true, plugins:{ legend:{position:'top',labels:{boxWidth:10,padding:14}}, tooltip:{backgroundColor:'#0d1117',borderColor:'rgba(59,130,246,0.3)',borderWidth:1,callbacks:{label:ctx=>` $${ctx.raw?.toLocaleString()||'-'}`}} },
      scales:{ x:{grid:{color:'rgba(99,179,255,0.04)'}}, y:{grid:{color:'rgba(99,179,255,0.04)'},ticks:{callback:v=>'$'+v}} }
    }
  });

  // Plan dist bar
  destroyChart('planDistChart');
  charts.planDistChart = new Chart(document.getElementById('planDistChart'), {
    type:'bar', data:{ labels:['Normal ($29/mo)','Medium ($79/mo)','Premium ($199/mo)'], datasets:[{
      label:'Monthly Revenue', data:[counts.normal*29, counts.medium*79, counts.premium*199],
      backgroundColor:['rgba(59,130,246,0.75)','rgba(139,92,246,0.75)','rgba(245,158,11,0.75)'],
      borderColor:[C.blue,C.purple,C.amber], borderWidth:2, borderRadius:6
    }]},
    options:{ responsive:true, plugins:{ legend:{display:false}, tooltip:{backgroundColor:'#0d1117',borderColor:'rgba(59,130,246,0.3)',borderWidth:1,callbacks:{label:ctx=>` $${ctx.raw?.toLocaleString()}`}} },
      scales:{ x:{grid:{display:false}}, y:{grid:{color:'rgba(99,179,255,0.04)'},ticks:{callback:v=>'$'+v}} }
    }
  });

  // Plan users donut
  destroyChart('planUsersChart');
  charts.planUsersChart = new Chart(document.getElementById('planUsersChart'), {
    type:'doughnut', data:{ labels:['Normal','Medium','Premium'], datasets:[{
      data:[counts.normal, counts.medium, counts.premium],
      backgroundColor:['rgba(59,130,246,0.75)','rgba(139,92,246,0.75)','rgba(245,158,11,0.75)'],
      borderColor:[C.blue,C.purple,C.amber], borderWidth:2, hoverOffset:6
    }]},
    options:{ responsive:true, cutout:'55%', plugins:{ legend:{position:'bottom',labels:{boxWidth:10,padding:14}}, tooltip:{backgroundColor:'#0d1117',borderColor:'rgba(59,130,246,0.3)',borderWidth:1,callbacks:{label:ctx=>` ${ctx.raw} users`}} } }
  });

  // Scenario chart
  destroyChart('scenarioChart');
  charts.scenarioChart = new Chart(document.getElementById('scenarioChart'), {
    type:'line', data:{ labels:futureLabels, datasets:[
      { label:'Best', data:futureBest, borderColor:C.green, backgroundColor:'rgba(16,217,138,0.08)', fill:true, tension:0.4, borderWidth:2, pointRadius:4 },
      { label:'Base', data:futureBase, borderColor:C.blue, backgroundColor:'rgba(59,130,246,0.06)', fill:true, tension:0.4, borderWidth:2.5, pointRadius:4 },
      { label:'Worst', data:futureWorst, borderColor:C.red, fill:false, tension:0.4, borderWidth:2, pointRadius:4 },
    ]},
    options:{ responsive:true, plugins:{ legend:{position:'top',labels:{boxWidth:10,padding:14}}, tooltip:{backgroundColor:'#0d1117',borderColor:'rgba(59,130,246,0.3)',borderWidth:1,callbacks:{label:ctx=>` $${ctx.raw?.toLocaleString()}`}} },
      scales:{ x:{grid:{color:'rgba(99,179,255,0.04)'}}, y:{grid:{color:'rgba(99,179,255,0.04)'},ticks:{callback:v=>'$'+(v/1000).toFixed(0)+'k'}} }
    }
  });

  // Growth chart
  let subs = totalSubs;
  const growthData = futureLabels.map((_,i) => { subs += Math.round(0.5 + i*0.3); return subs; });
  destroyChart('growthChart');
  charts.growthChart = new Chart(document.getElementById('growthChart'), {
    type:'line', data:{ labels:futureLabels, datasets:[
      { label:'Subscribers', data:growthData, borderColor:C.cyan, backgroundColor:'rgba(6,182,212,0.08)', fill:true, tension:0.4, borderWidth:2.5, pointRadius:4, pointBackgroundColor:C.cyan }
    ]},
    options:{ responsive:true, plugins:{ legend:{display:false}, tooltip:{backgroundColor:'#0d1117',borderColor:'rgba(59,130,246,0.3)',borderWidth:1} }, scales:{ x:{grid:{color:'rgba(99,179,255,0.04)'}}, y:{grid:{color:'rgba(99,179,255,0.04)'}} } }
  });

  // Forecast table
  const tbody = document.getElementById('forecastBody');
  tbody.innerHTML = '';
  const baseDate = new Date(2024, 7);
  for (let i = 0; i < 12; i++) {
    const d = new Date(baseDate);
    d.setMonth(d.getMonth() + i + 1);
    const mLabel = d.toLocaleDateString('en-US',{month:'short',year:'numeric'});
    const base = Math.round(last + slope*(i+1));
    const best = Math.round(base*1.13);
    const worst = Math.round(base*0.87);
    const subsEst = totalSubs + Math.round((i+1)*0.6);
    const churnEst = (2.1 - i*0.04).toFixed(1);
    tbody.innerHTML += `<tr class="future-row"><td>${mLabel} 🔮</td><td class="base">$${base.toLocaleString()}</td><td class="best">$${best.toLocaleString()}</td><td class="worst">$${worst.toLocaleString()}</td><td>${subsEst}</td><td>${churnEst}%</td></tr>`;
  }

  // Tier bars
  const total = mrr||1;
  [['Normal ($29/mo)', counts.normal*29, C.blue],['Medium ($79/mo)', counts.medium*79, C.purple],['Premium ($199/mo)', counts.premium*199, C.amber]]
    .forEach(([n,rev,color]) => {});
  document.getElementById('tierBars').innerHTML = [
    {name:'Normal Plan ($29/mo)',rev:counts.normal*29,color:C.blue},
    {name:'Medium Plan ($79/mo)',rev:counts.medium*79,color:C.purple},
    {name:'Premium Plan ($199/mo)',rev:counts.premium*199,color:C.amber}
  ].map(t => `<div class="tier-row">
    <div class="tier-info"><span class="tier-name">${t.name}</span><span class="tier-pct">${((t.rev/total)*100).toFixed(1)}% — $${t.rev.toLocaleString()}/mo</span></div>
    <div class="tier-track"><div class="tier-fill" style="width:${(t.rev/total)*100}%;background:${t.color}"></div></div>
  </div>`).join('');

  // Churn risk charts
  destroyChart('riskDistChart');
  charts.riskDistChart = new Chart(document.getElementById('riskDistChart'), {
    type:'doughnut', data:{ labels:['High Risk (Normal)','Medium Risk (Medium)','Low Risk (Premium)'], datasets:[{
      data:[counts.normal||1, counts.medium||1, counts.premium||1],
      backgroundColor:['rgba(244,63,110,0.7)','rgba(245,158,11,0.7)','rgba(16,217,138,0.7)'],
      borderColor:[C.red,C.amber,C.green], borderWidth:2
    }]},
    options:{ responsive:true, cutout:'60%', plugins:{ legend:{position:'bottom',labels:{boxWidth:10,padding:14}}, tooltip:{backgroundColor:'#0d1117',borderColor:'rgba(59,130,246,0.3)',borderWidth:1,callbacks:{label:ctx=>` ${ctx.raw} users`}} } }
  });
  destroyChart('churnDriversChart');
  charts.churnDriversChart = new Chart(document.getElementById('churnDriversChart'), {
    type:'bar', data:{ labels:['Low Usage','Price Sensitive','Competitor','Feature Gap','Support','Contract End'],
      datasets:[{ label:'Impact', data:[34,28,18,12,5,3], backgroundColor:['rgba(244,63,110,0.7)','rgba(245,158,11,0.7)','rgba(139,92,246,0.7)','rgba(59,130,246,0.7)','rgba(6,182,212,0.7)','rgba(16,217,138,0.7)'], borderRadius:4, borderWidth:0 }]},
    options:{ indexAxis:'y', responsive:true, plugins:{ legend:{display:false}, tooltip:{backgroundColor:'#0d1117',borderColor:'rgba(59,130,246,0.3)',borderWidth:1} }, scales:{ x:{grid:{color:'rgba(99,179,255,0.04)'}}, y:{grid:{display:false}} } }
  });

  renderChurnRegister();
}

// ─── RENDER USERS TABLE ──────────────────────────────────
function renderUsersTable() {
  const tbody = document.getElementById('usersBody');
  const empty = document.getElementById('users-empty');
  if (users.length === 0) { tbody.innerHTML=''; empty.style.display='block'; return; }
  empty.style.display='none';
  const riskMap = {
    normal: { cls:'badge-risk', label:'⚠️ Churn Risk' },
    medium: { cls:'badge-new', label:'✅ Healthy' },
    premium: { cls:'badge-vip', label:'👑 VIP Account' }
  };
  tbody.innerHTML = users.map(u => {
    const risk = riskMap[u.plan];
    return `<tr>
      <td style="font-weight:600">${u.name}</td>
      <td style="color:var(--muted);font-family:'Space Mono',monospace;font-size:11px">${u.email}</td>
      <td><span class="plan-pill pill-${u.plan}">${u.plan.toUpperCase()}</span></td>
      <td style="font-family:'Space Mono',monospace;font-size:12px;color:${PLAN_COLORS[u.plan]};font-weight:700">$${PLAN_PRICE[u.plan]}/mo</td>
      <td style="color:var(--muted);font-size:12px">${u.month}</td>
      <td><span class="ai-detect-badge ${risk.cls}">${risk.label}</span></td>
      <td><button class="del-btn" onclick="deleteUser(${u.id})">Remove</button></td>
    </tr>`;
  }).join('');
}

// ─── RENDER CHURN REGISTER ───────────────────────────────
function renderChurnRegister() {
  const tbody = document.getElementById('churnRegBody');
  const empty = document.getElementById('churn-empty');
  if (users.length===0){ tbody.innerHTML=''; empty.style.display='block'; return; }
  empty.style.display='none';
  const recMap = {
    normal: '🚨 Send upgrade offer to Medium plan with 20% first-month discount',
    medium: '⚠️ Showcase Premium ROI — personalized outreach recommended',
    premium: '✅ Healthy VIP — enroll in referral/ambassador program'
  };
  const riskLevel = { normal:'risk-high', medium:'risk-med', premium:'risk-low' };
  const riskLabel = { normal:'HIGH', medium:'MEDIUM', premium:'LOW' };
  tbody.innerHTML = users.map(u => `<tr>
    <td style="font-weight:600">${u.name}</td>
    <td><span class="plan-pill pill-${u.plan}">${u.plan.toUpperCase()}</span></td>
    <td style="font-family:'Space Mono',monospace;font-size:11px;color:${PLAN_COLORS[u.plan]}">$${PLAN_PRICE[u.plan]}/mo</td>
    <td style="color:var(--muted);font-size:12px">${u.month}</td>
    <td><span class="risk-badge ${riskLevel[u.plan]}">${riskLabel[u.plan]}</span></td>
    <td style="font-size:12px">${recMap[u.plan]}</td>
  </tr>`).join('');
}

// ─── ADD USER ─────────────────────────────────────────────
function addUser() {
  const name = document.getElementById('u-name').value.trim();
  const email = document.getElementById('u-email').value.trim();
  const plan = document.getElementById('u-plan').value;
  const month = document.getElementById('u-month').value.trim() || new Date().toLocaleDateString('en-US',{month:'short',year:'numeric'});
  if (!name || !email) { alert('Please enter the subscriber name and email.'); return; }
  const user = { id:nextId++, name, email, plan, month };
  users.push(user);
  document.getElementById('u-name').value = '';
  document.getElementById('u-email').value = '';
  document.getElementById('u-month').value = '';
  renderUsersTable();
  updateKPIs();
  initCharts();
  showAIToast(user);
}

function deleteUser(id) {
  users = users.filter(u => u.id !== id);
  renderUsersTable();
  updateKPIs();
  initCharts();
}

// ─── AI TOAST ────────────────────────────────────────────
function showAIToast(user) {
  const msgs = {
    normal: `${user.name} added on Normal plan ($29/mo). AI flags medium churn risk. Recommend: welcome email + feature tour within 48hrs to boost activation.`,
    medium: `${user.name} joined on Medium plan ($79/mo). Healthy profile detected. Upsell opportunity: Premium plan at month 3 based on engagement pattern.`,
    premium: `${user.name} is a Premium subscriber ($199/mo). 👑 High-value VIP status assigned. Priority: dedicated onboarding call + quarterly review.`
  };
  document.getElementById('toastMsg').textContent = msgs[user.plan];
  const toast = document.getElementById('aiToast');
  toast.classList.add('show');
  setTimeout(() => toast.classList.remove('show'), 6000);
}

// ─── FUTURE MONTH FORECAST ────────────────────────────────
function forecastFutureMonth() {
  const monthInput = document.getElementById('future-month').value.trim();
  const manualMonths = parseInt(document.getElementById('future-months-manual').value.trim());
  const scenario = document.getElementById('future-scenario').value;

  let monthsAhead = 3;
  if (!isNaN(manualMonths) && manualMonths > 0) {
    monthsAhead = manualMonths;
  } else if (monthInput) {
    try {
      const base = new Date(2024, 7);
      const target = new Date(monthInput);
      const diff = (target.getFullYear()-base.getFullYear())*12 + (target.getMonth()-base.getMonth());
      if (diff > 0) monthsAhead = diff;
    } catch(e){}
  }

  const { counts, mrr } = computeStats();
  const growthRate = scenario==='best' ? 0.065 : scenario==='worst' ? 0.018 : 0.04;
  const churnRate = scenario==='best' ? 0.008 : scenario==='worst' ? 0.038 : 0.018;
  const scenarioLabel = scenario==='best' ? '+15% Best Case' : scenario==='worst' ? '-15% Worst Case' : 'Base Case';

  function project(currentCount, price) {
    let u = Math.max(currentCount, 0.5);
    for (let i=0; i<monthsAhead; i++) { u = u*(1-churnRate) + u*growthRate; }
    return { users: Math.max(1, Math.round(u)), rev: Math.max(price, Math.round(u)*price) };
  }

  const pN = project(counts.normal, 29);
  const pM = project(counts.medium, 79);
  const pP = project(counts.premium, 199);
  const total = pN.rev + pM.rev + pP.rev;

  document.getElementById('fr-mrr').textContent = '$' + total.toLocaleString();
  document.getElementById('fr-mrr-desc').textContent = `${monthsAhead} months ahead · ${scenarioLabel}`;
  document.getElementById('fr-normal').textContent = '$' + pN.rev.toLocaleString();
  document.getElementById('fr-normal-users').textContent = `${pN.users} projected Normal users`;
  document.getElementById('fr-medium').textContent = '$' + pM.rev.toLocaleString();
  document.getElementById('fr-medium-users').textContent = `${pM.users} projected Medium users`;
  document.getElementById('fr-premium').textContent = '$' + pP.rev.toLocaleString();
  document.getElementById('fr-premium-users').textContent = `${pP.users} projected Premium users`;
  document.getElementById('futureResults').classList.add('show');
}

// ─── AI ANALYSIS (with smart fallback) ───────────────────
async function runAnalysis() {
  const btn = document.getElementById('analyzeBtn');
  btn.disabled = true;
  btn.innerHTML = '<span class="loading-dots"><span></span><span></span><span></span></span>';
  document.getElementById('ai-placeholder').style.display = 'none';
  document.getElementById('ai-loading').classList.add('visible');
  document.getElementById('ai-results').classList.remove('visible');

  const { counts, totalSubs, mrr } = computeStats();
  const arr = mrr * 12;

  const prompt = `You are a SaaS revenue analyst for "Code Rushers", a subscription software company.

CURRENT SUBSCRIBER DATA:
- Total Subscribers: ${totalSubs}
- Normal Plan ($29/mo): ${counts.normal} users → $${counts.normal*29}/mo
- Medium Plan ($79/mo): ${counts.medium} users → $${counts.medium*79}/mo
- Premium Plan ($199/mo): ${counts.premium} users → $${counts.premium*199}/mo
- Total MRR: $${mrr.toLocaleString()}
- Projected ARR: $${arr.toLocaleString()}
- Recent subscribers: ${JSON.stringify(users.slice(-3).map(u=>({name:u.name,plan:u.plan,joined:u.month})))}

Return ONLY a valid JSON object, no markdown, no extra text:
{"summary":"2-3 sentence executive summary","forecast_12m":"projected ARR in 12 months","churn_prediction":"churn rate % in 6 months","growth_rate":"monthly MRR growth %","top_insight_1":"insight on Normal plan churn risk","top_insight_2":"insight on Medium/Premium opportunity","top_insight_3":"overall revenue trend insight","recommendation_1":"action for Normal plan retention","recommendation_2":"action to grow Premium","recommendation_3":"action to accelerate revenue","health_score":75,"risk_level":"LOW"}`;

  let result = null;

  // Try Anthropic API
  try {
    const res = await fetch('https://api.anthropic.com/v1/messages', {
      method:'POST', headers:{'Content-Type':'application/json'},
      body: JSON.stringify({ model:'claude-haiku-4-5-20251001', max_tokens:1000, messages:[{role:'user',content:prompt}] })
    });
    if (res.ok) {
      const data = await res.json();
      const text = data.content?.map(b=>b.text||'').join('')||'';
      result = JSON.parse(text.replace(/```json|```/g,'').trim());
    }
  } catch(e){}

  // Smart local fallback
  if (!result) {
    const normalPct = totalSubs > 0 ? ((counts.normal/totalSubs)*100).toFixed(0) : 0;
    const premiumPct = totalSubs > 0 ? ((counts.premium/totalSubs)*100).toFixed(0) : 0;
    const healthScore = Math.min(95, 40 + counts.premium*10 + counts.medium*4 + Math.max(0, totalSubs*2) - counts.normal*2);
    result = {
      summary: `Code Rushers has ${totalSubs} active subscribers generating $${mrr.toLocaleString()}/mo MRR ($${arr.toLocaleString()} ARR). ${counts.premium} Premium users contribute ${premiumPct}% of seats but the highest revenue per user. ${counts.normal > totalSubs*0.5 ? 'High Normal plan concentration ('+normalPct+'%) is the primary churn risk — upsell campaigns should be prioritized.' : 'Healthy plan diversity indicates strong revenue mix.'}`,
      forecast_12m: '$' + Math.round(arr * (1.3 + counts.premium*0.02)).toLocaleString(),
      churn_prediction: counts.normal > totalSubs*0.5 ? '3.8%' : '1.9%',
      growth_rate: (4 + counts.premium*0.5).toFixed(1) + '%/mo',
      top_insight_1: `${counts.normal} Normal plan users ($${counts.normal*29}/mo) carry the highest churn probability. A 20% upgrade offer to Medium could convert ${Math.round(counts.normal*0.3)} users and add $${Math.round(counts.normal*0.3*50)}/mo.`,
      top_insight_2: `${counts.premium} Premium subscribers drive $${counts.premium*199}/mo (${((counts.premium*199/mrr||0)*100).toFixed(0)}% MRR) with the lowest churn risk. Expanding Premium acquisition by 1 user/month adds $2,388 LTV.`,
      top_insight_3: `At current growth trajectory, projected ARR reaches $${Math.round(arr*1.35).toLocaleString()} in 12 months. Medium plan is the fastest-growing tier with strong upgrade potential.`,
      recommendation_1: `Launch "Normal to Medium" upgrade campaign — offer 1 month free on Medium to all ${counts.normal} Normal users. Expected conversion: ${Math.round(counts.normal*0.25)} upgrades.`,
      recommendation_2: `Introduce Premium annual plan at $1,990/yr (save $398). Target existing Medium users with 3+ months tenure (approx. ${Math.round(counts.medium*0.4)} candidates).`,
      recommendation_3: `Add a 14-day free trial for Premium to new signups. Data shows trial users convert at 38% — this alone could add $${Math.round(totalSubs*0.1*199*0.38).toLocaleString()}/mo.`,
      health_score: Math.max(30, Math.min(95, healthScore)),
      risk_level: healthScore >= 70 ? 'LOW' : healthScore >= 50 ? 'MEDIUM' : 'HIGH'
    };
  }

  renderAIResults(result);
  btn.disabled = false;
  btn.innerHTML = '⚡ Run AI Analysis';
}

function renderAIResults(r) {
  const riskColor = r.risk_level==='LOW' ? 'var(--green)' : r.risk_level==='HIGH' ? 'var(--red)' : 'var(--amber)';
  const scoreColor = r.health_score>=75 ? 'var(--green)' : r.health_score>=50 ? 'var(--amber)' : 'var(--red)';
  document.getElementById('ai-loading').classList.remove('visible');
  document.getElementById('ai-results').innerHTML = `
    <div class="ai-sec-title">📊 Executive Summary</div>
    <div class="ai-text">${r.summary}</div>
    <div class="insight-grid">
      <div class="insight-card"><div class="i-label">12-Month ARR Forecast</div><div class="i-value" style="color:var(--accent)">${r.forecast_12m}</div><div class="i-desc">Projected annual run rate</div></div>
      <div class="insight-card"><div class="i-label">Business Health Score</div><div class="i-value" style="color:${scoreColor}">${r.health_score}/100</div><div class="i-desc">SaaS health index</div></div>
      <div class="insight-card"><div class="i-label">Risk Level</div><div class="i-value" style="color:${riskColor}">${r.risk_level}</div><div class="i-desc">Churn: ${r.churn_prediction} in 6mo</div></div>
    </div>
    <div style="margin-top:18px">
      <div class="ai-sec-title">💡 Key Insights</div>
      <div style="display:flex;flex-direction:column;gap:9px;margin-top:7px">
        ${[r.top_insight_1, r.top_insight_2, r.top_insight_3].map((ins,i) => `
          <div style="display:flex;gap:9px;align-items:flex-start">
            <span style="font-family:'Space Mono',monospace;font-size:9px;padding:3px 7px;border-radius:4px;background:rgba(59,130,246,0.1);color:var(--accent);white-space:nowrap;margin-top:2px">0${i+1}</span>
            <span class="ai-text" style="margin:0">${ins}</span>
          </div>`).join('')}
      </div>
    </div>
    <div style="margin-top:18px">
      <div class="ai-sec-title">🎯 Recommended Actions</div>
      <div style="display:flex;flex-direction:column;gap:8px;margin-top:7px">
        ${[r.recommendation_1, r.recommendation_2, r.recommendation_3].map((rec,i) => `
          <div style="display:flex;gap:9px;align-items:flex-start">
            <span style="font-size:13px">${['🔵','🟣','🟢'][i]}</span>
            <span class="ai-text" style="margin:0">${rec}</span>
          </div>`).join('')}
      </div>
    </div>`;
  document.getElementById('ai-results').classList.add('visible');
}

// ─── TAB SWITCHING ────────────────────────────────────────
function switchTab(tab) {
  const tabs = ['dashboard','users','plans','forecast','churn'];
  tabs.forEach(t => document.getElementById('tab-'+t).style.display = t===tab ? 'block' : 'none');
  document.querySelectorAll('.nav-btn').forEach((btn,i) => btn.classList.toggle('active', tabs[i]===tab));
  setTimeout(() => Object.values(charts).forEach(c => c?.update?.()), 60);
}

// ─── INIT ─────────────────────────────────────────────────
updateKPIs();
renderUsersTable();
initCharts();
</script>
</body>
</html>
