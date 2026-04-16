import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="AIrcade — Pong", page_icon="🏓", layout="centered", initial_sidebar_state="collapsed")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif !important; background: #000 !important; color: #f5f5f7 !important; }
#MainMenu, footer, header { display: none !important; }
.block-container { padding: 1.5rem 1rem !important; max-width: 700px; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div style='text-align:center;padding:0.5rem 0 1.5rem'>
    <h1 style='font-size:2rem;font-weight:700;letter-spacing:-1px;color:#f5f5f7;margin-bottom:4px'>AIrcade</h1>
    <p style='color:#636366;font-size:13px'>Pong · AI learns your patterns using Q-Learning</p>
</div>
""", unsafe_allow_html=True)

PONG_HTML = """<!DOCTYPE html>
<html>
<head>
<style>
* { box-sizing: border-box; margin: 0; padding: 0; }
body { background: #000; display: flex; justify-content: center; padding: 8px; font-family: 'Inter', monospace; color: #f5f5f7; }
#wrap { display: flex; flex-direction: column; align-items: center; width: 640px; }
#header { display: flex; align-items: center; justify-content: space-between; width: 620px; margin-bottom: 8px; }
#title { font-size: 12px; font-weight: 600; color: #636366; letter-spacing: 3px; text-transform: uppercase; }
#scores { display: flex; gap: 40px; }
.sb { text-align: center; }
.sl { font-size: 9px; color: #636366; text-transform: uppercase; letter-spacing: 1px; }
.sn { font-size: 30px; font-weight: 700; color: #f5f5f7; line-height: 1; }
canvas { border: 1px solid rgba(255,255,255,0.08); border-radius: 6px; display: block; }
#info { width: 620px; display: flex; justify-content: space-between; margin-top: 6px; }
#ai-status { font-size: 10px; color: #48484a; }
#ai-level { font-size: 10px; color: #2997ff; font-weight: 600; }
#commentary { width: 620px; margin-top: 5px; min-height: 18px; font-size: 11px; color: #636366; text-align: center; font-style: italic; }
.stats { width: 620px; display: grid; grid-template-columns: repeat(4,1fr); gap: 6px; margin-top: 8px; }
.stat { background: #111; border: 1px solid rgba(255,255,255,0.06); border-radius: 10px; padding: 8px; text-align: center; }
.stl { font-size: 9px; color: #48484a; text-transform: uppercase; letter-spacing: 0.5px; }
.stv { font-size: 15px; font-weight: 600; color: #f5f5f7; margin-top: 2px; }
.qbox { width: 620px; background: #111; border: 1px solid rgba(255,255,255,0.06); border-radius: 10px; padding: 10px; margin-top: 8px; }
.ql { font-size: 9px; color: #48484a; text-transform: uppercase; letter-spacing: 0.5px; margin-bottom: 6px; }
.qrow { display: flex; align-items: center; gap: 8px; margin-bottom: 4px; }
.qa { font-size: 10px; color: #636366; width: 34px; }
.qbg { flex: 1; height: 5px; background: #1c1c1e; border-radius: 3px; overflow: hidden; }
.qfill { height: 100%; border-radius: 3px; transition: width 0.25s; }
.qv { font-size: 10px; color: #48484a; width: 38px; text-align: right; }
.ctrls { display: flex; gap: 8px; margin-top: 10px; align-items: center; }
select { font-family: monospace; font-size: 12px; padding: 6px 10px; background: #111; color: #f5f5f7; border: 1px solid rgba(255,255,255,0.1); border-radius: 8px; cursor: pointer; outline: none; }
button { font-family: monospace; font-size: 12px; padding: 7px 22px; background: #2997ff; color: #fff; border: none; border-radius: 20px; cursor: pointer; font-weight: 500; }
button:hover { opacity: 0.85; }
#hint { font-size: 10px; color: #3a3a3c; margin-top: 5px; }
</style>
</head>
<body>
<div id="wrap">
  <div id="header">
    <div id="title">Pong</div>
    <div id="scores">
      <div class="sb"><div class="sl">You</div><div class="sn" id="ps">0</div></div>
      <div class="sb"><div class="sl">AI</div><div class="sn" id="as">0</div></div>
    </div>
  </div>
  <canvas id="c" width="620" height="360"></canvas>
  <div id="info">
    <div id="ai-status">Rallies: <span id="ep">0</span></div>
    <div id="ai-level"><span id="lvl">Learning...</span></div>
  </div>
  <div id="commentary">Press Start — Arrow keys or W·S to move</div>
  <div class="stats">
    <div class="stat"><div class="stl">AI Win Rate</div><div class="stv" id="wr">0%</div></div>
    <div class="stat"><div class="stl">Ball Speed</div><div class="stv" id="spd">—</div></div>
    <div class="stat"><div class="stl">AI Reaction</div><div class="stv" id="react">—</div></div>
    <div class="stat"><div class="stl">Your Pattern</div><div class="stv" id="pat">?</div></div>
  </div>
  <div class="qbox">
    <div class="ql">AI Q-Values — what the AI is thinking</div>
    <div class="qrow"><div class="qa">Up</div><div class="qbg"><div class="qfill" id="qu" style="width:33%;background:#2997ff"></div></div><div class="qv" id="qvu">0.00</div></div>
    <div class="qrow"><div class="qa">Stay</div><div class="qbg"><div class="qfill" id="qst" style="width:33%;background:#30d158"></div></div><div class="qv" id="qvs">0.00</div></div>
    <div class="qrow"><div class="qa">Down</div><div class="qbg"><div class="qfill" id="qdn" style="width:33%;background:#ff453a"></div></div><div class="qv" id="qvd">0.00</div></div>
  </div>
  <div class="ctrls">
    <select id="diff"><option value="easy">Easy</option><option value="medium" selected>Medium</option><option value="hard">Hard</option></select>
    <button id="btn">Start</button>
  </div>
  <div id="hint">Arrow keys / W·S to control your paddle (blue)</div>
</div>

<script>
const cv=document.getElementById('c'),ctx=cv.getContext('2d');
const W=cv.width,H=cv.height;
const GOAL_H=120,GOAL_Y=H/2-GOAL_H/2,WALL_W=8;
const PH=80,PW=10,BR=5.5;
const PAD_X_P=WALL_W+18,PAD_X_AI=W-WALL_W-18-PW;

let running=false,aid=null;
let ps=0,as=0,ep=0,aiW=0;
let rLen=0,tRally=0,rCount=0,pmv=[];
let countdown=0,cdFrame=0,waiting=false,launchDir=1;
let flashTimer=0,flashColor='';
let particles=[];
let burstDone=false,burstTimer=0,pendingDir=0;
let ballTrail=[];

const P={x:PAD_X_P,y:H/2-PH/2};
const AI={x:PAD_X_AI,y:H/2-PH/2};
const ball={x:W/2,y:H/2,vx:0,vy:0};

const keys={};
document.addEventListener('keydown',e=>{keys[e.key]=true;if(['ArrowUp','ArrowDown'].includes(e.key))e.preventDefault();});
document.addEventListener('keyup',e=>{keys[e.key]=false;});

const ACT=['up','stay','down'],Q={};
function getState(b,a){
  const by=Math.floor(b.y/(H/8));
  const ry=Math.floor((b.y-(a.y+PH/2))/(H/8));
  const vd=b.vx>0?1:0;
  const spd=Math.sqrt(b.vx*b.vx+b.vy*b.vy)>3?'f':'s';
  // Is ball behind AI (past the paddle)?
  const behind=b.x>AI.x+PW?1:0;
  return `${Math.max(0,Math.min(7,by))}_${Math.max(-8,Math.min(8,ry))}_${vd}_${spd}_${behind}`;
}
function gQ(s,a){if(!Q[s])Q[s]={up:0,stay:0,down:0};return Q[s][a];}
function sQ(s,a,v){if(!Q[s])Q[s]={up:0,stay:0,down:0};Q[s][a]=v;}
let lS=null,lA=null,eps=0.04,diff='medium';

function seedQ(){
  for(let b=0;b<8;b++) for(let r=-8;r<=8;r++) for(let v=0;v<2;v++) for(const f of['f','s']) for(const bh of[0,1]){
    const s=`${b}_${r}_${v}_${f}_${bh}`;
    Q[s]={up:0,stay:0,down:0};
    if(bh===1){
      // Ball is behind AI — center paddle to intercept rebound
      if(r<-1){Q[s].up=3;Q[s].stay=1;}
      else if(r>1){Q[s].down=3;Q[s].stay=1;}
      else{Q[s].stay=4;}
    } else if(v===1){
      // Ball coming toward AI
      if(r<-2){Q[s].up=4;Q[s].down=-2;}
      else if(r>2){Q[s].down=4;Q[s].up=-2;}
      else if(r<-0.5){Q[s].up=2;Q[s].stay=1;}
      else if(r>0.5){Q[s].down=2;Q[s].stay=1;}
      else{Q[s].stay=3;Q[s].up=1;Q[s].down=1;}
    } else {
      Q[s].stay=1;
    }
  }
}
seedQ();
const LR=0.5,GM=0.95;

function aiDecide(b,a){
  if(diff==='easy'&&Math.random()<0.25)return ACT[Math.floor(Math.random()*3)];
  const s=getState(b,a);
  if(Math.random()<eps)return ACT[Math.floor(Math.random()*3)];
  const qs=ACT.map(x=>gQ(s,x)),mx=Math.max(...qs);
  const best=ACT[qs.indexOf(mx)];
  if(best!=='stay'&&gQ(s,'stay')>=mx-0.3)return 'stay';
  return best;
}
function learnQ(r){
  if(!lS||!lA)return;
  const s=getState(ball,AI),mn=Math.max(...ACT.map(a=>gQ(s,a)));
  sQ(lS,lA,gQ(lS,lA)+LR*(r+GM*mn-gQ(lS,lA)));
}

function spawnParticles(x,y,color){
  for(let i=0;i<30;i++){
    const angle=Math.random()*Math.PI*2;
    const speed=Math.random()*5+2;
    particles.push({x,y,vx:Math.cos(angle)*speed,vy:Math.sin(angle)*speed,life:1,color});
  }
}

function startCountdown(dir){
  waiting=true;launchDir=dir;countdown=3;cdFrame=0;
  ball.x=W/2;ball.y=H/2;ball.vx=0;ball.vy=0;
  ballTrail=[];
  P.y=H/2-PH/2;
  AI.y=H/2-PH/2;
}

function launchBall(){
  const total=ps+as;
  const sp=Math.min(7,1+total*0.1);
  const a=(Math.random()*5-2.5)*Math.PI/180;
  ball.vx=launchDir*sp*Math.cos(a);
  ball.vy=sp*Math.sin(a);
  rLen=0;waiting=false;countdown=0;
}

function detectPat(){
  if(pmv.length<10)return '?';
  const l=pmv.slice(-20),u=l.filter(x=>x==='up').length,d=l.filter(x=>x==='down').length;
  if(u>d*1.5)return 'Top';if(d>u*1.5)return 'Bottom';return 'Center';
}
const cmts=[
  ["Nice shot!","AI confused!","Keep it up!","Gap found!"],
  ["AI adapting...","Learned that!","Getting smarter...","Watch out!"],
  ["AI dominates!","Knows your moves!","Unstoppable!","Predicted!"]
];
let ctimer=0;
function setComm(t){document.getElementById('commentary').textContent=t;}
function aiLvl(){return Math.min(100,Math.floor(ep/1.5));}

function updateQViz(s){
  if(!Q[s])return;
  const v=ACT.map(a=>Q[s][a]),mn=Math.min(...v),mx=Math.max(...v),rng=mx-mn||1;
  document.getElementById('qu').style.width=Math.max(2,((v[0]-mn)/rng)*100)+'%';
  document.getElementById('qst').style.width=Math.max(2,((v[1]-mn)/rng)*100)+'%';
  document.getElementById('qdn').style.width=Math.max(2,((v[2]-mn)/rng)*100)+'%';
  document.getElementById('qvu').textContent=v[0].toFixed(2);
  document.getElementById('qvs').textContent=v[1].toFixed(2);
  document.getElementById('qvd').textContent=v[2].toFixed(2);
}

function drawGoalWalls(x,color){
  ctx.fillStyle=color;
  ctx.fillRect(x,0,WALL_W,GOAL_Y);
  ctx.fillRect(x,GOAL_Y+GOAL_H,WALL_W,H-(GOAL_Y+GOAL_H));
  // Post circles
  ctx.fillStyle='#636366';
  ctx.beginPath();ctx.arc(x+WALL_W/2,GOAL_Y,5,0,Math.PI*2);ctx.fill();
  ctx.beginPath();ctx.arc(x+WALL_W/2,GOAL_Y+GOAL_H,5,0,Math.PI*2);ctx.fill();
}

function drawPad(x,y,col,glowIntensity){
  if(glowIntensity>0){
    ctx.shadowBlur=glowIntensity*25;
    ctx.shadowColor=col;
  }
  ctx.fillStyle=col;
  ctx.beginPath();ctx.roundRect(x,y,PW,PH,3);ctx.fill();
  ctx.shadowBlur=0;ctx.shadowColor='transparent';
}

function drawSpeedBar(){
  const spd=Math.sqrt(ball.vx*ball.vx+ball.vy*ball.vy);
  const maxSpd=7;
  const pct=Math.min(1,spd/maxSpd);
  const barH=H*0.6,barW=4;
  const barX=W/2-barW/2,barY=H*0.2;
  // bg
  ctx.fillStyle='rgba(255,255,255,0.05)';
  ctx.beginPath();ctx.roundRect(barX,barY,barW,barH,2);ctx.fill();
  // fill
  const fillH=barH*pct;
  const col=pct<0.4?'#30d158':pct<0.7?'#ff9f0a':'#ff453a';
  ctx.fillStyle=col;
  ctx.beginPath();ctx.roundRect(barX,barY+barH-fillH,barW,fillH,2);ctx.fill();
  // label
  ctx.fillStyle='rgba(255,255,255,0.2)';
  ctx.font='8px monospace';ctx.textAlign='center';
  ctx.fillText('SPD',W/2,barY-6);
}

function gameLoop(){
  const lv=aiLvl();

  // ── Countdown ──────────────────────────────────────────────────────
  if(waiting){
    cdFrame++;
    if(cdFrame%60===0&&countdown>0){
      countdown--;
      if(countdown===0)launchBall();
    }
    ctx.fillStyle='#0a0a0a';ctx.fillRect(0,0,W,H);
    ctx.strokeStyle='rgba(255,255,255,0.04)';ctx.setLineDash([8,8]);
    ctx.beginPath();ctx.moveTo(W/2,0);ctx.lineTo(W/2,H);ctx.stroke();ctx.setLineDash([]);
    drawGoalWalls(0,'#2c2c2e');
    drawGoalWalls(W-WALL_W,'#2c2c2e');
    drawPad(P.x,P.y,'#2997ff',0);
    drawPad(AI.x,AI.y,'#ff453a',0);
    ctx.fillStyle='rgba(255,255,255,0.15)';
    ctx.beginPath();ctx.arc(W/2,H/2,BR,0,Math.PI*2);ctx.fill();
    // Draw particles during countdown too
    particles=particles.filter(p=>p.life>0);
    particles.forEach(p=>{p.x+=p.vx;p.y+=p.vy;p.vy+=0.15;p.life-=0.025;});
    particles.forEach(p=>{
      ctx.globalAlpha=p.life;
      ctx.fillStyle=p.color;
      ctx.beginPath();ctx.arc(p.x,p.y,3,0,Math.PI*2);ctx.fill();
    });
    ctx.globalAlpha=1;
    if(countdown>0){
      ctx.fillStyle='#ffffff';
      ctx.font='700 72px monospace';
      ctx.textAlign='center';ctx.textBaseline='middle';
      ctx.fillText(countdown,W/2,H/2);
    } else {
      ctx.fillStyle='#30d158';
      ctx.font='700 40px monospace';
      ctx.textAlign='center';ctx.textBaseline='middle';
      ctx.fillText('GO!',W/2,H/2);
    }
    aid=requestAnimationFrame(gameLoop);return;
  }

  // ── AI ──────────────────────────────────────────────────────────────
  const state=getState(ball,AI);
  const action=aiDecide(ball,AI);
  if(lS&&lA)learnQ(0);
  lS=state;lA=action;
  const ballSpd=Math.sqrt(ball.vx*ball.vx+ball.vy*ball.vy);
  const aiSpd=diff==='hard'?10:diff==='medium'?Math.min(9,5+ballSpd*0.5):4;
  const aiCenter=AI.y+PH/2,gap=ball.y-aiCenter;
  if(action==='up'&&gap<-5)AI.y=Math.max(0,AI.y-aiSpd);
  else if(action==='down'&&gap>5)AI.y=Math.min(H-PH,AI.y+aiSpd);

  // ── Player ──────────────────────────────────────────────────────────
  if(keys['ArrowUp']||keys['w']||keys['W']){P.y=Math.max(0,P.y-6);pmv.push('up');}
  else if(keys['ArrowDown']||keys['s']||keys['S']){P.y=Math.min(H-PH,P.y+6);pmv.push('down');}
  else pmv.push('stay');
  if(pmv.length>100)pmv.shift();

  // ── Ball ─────────────────────────────────────────────────────────────
  // Store trail
  ballTrail.push({x:ball.x,y:ball.y});
  if(ballTrail.length>12)ballTrail.shift();

  ball.x+=ball.vx;ball.y+=ball.vy;rLen++;

  if(ball.y-BR<0){ball.y=BR;ball.vy=Math.abs(ball.vy);}
  if(ball.y+BR>H){ball.y=H-BR;ball.vy=-Math.abs(ball.vy);}

  // Goal wall bounce
  if(ball.x-BR<WALL_W&&ball.vx<0&&(ball.y<GOAL_Y||ball.y>GOAL_Y+GOAL_H)){
    ball.x=WALL_W+BR;ball.vx=Math.abs(ball.vx);
  }
  if(ball.x+BR>W-WALL_W&&ball.vx>0&&(ball.y<GOAL_Y||ball.y>GOAL_Y+GOAL_H)){
    ball.x=W-WALL_W-BR;ball.vx=-Math.abs(ball.vx);
  }

  // ── Paddle collision — Player ────────────────────────────────────────
  const hitP=ball.x-BR<P.x+PW&&ball.x+BR>P.x&&ball.y>P.y&&ball.y<P.y+PH&&ball.vx<0;
  if(hitP){
    const rel=(ball.y-(P.y+PH/2))/(PH/2);
    ball.vx=Math.min(10,Math.abs(ball.vx)*1.06);
    ball.vy=Math.max(-3.5,Math.min(3.5,rel*4));
    ball.x=P.x+PW+BR; // push ball out front of paddle
  }

  // ── Paddle collision — back of player paddle ─────────────────────────
  const hitPBack=ball.x+BR>P.x&&ball.x-BR<P.x&&ball.y>P.y&&ball.y<P.y+PH&&ball.vx>0;
  if(hitPBack){
    ball.vx=-Math.abs(ball.vx);
    ball.x=P.x-BR;
  }

  // ── Paddle collision — AI ────────────────────────────────────────────
  const hitA=ball.x+BR>AI.x&&ball.x-BR<AI.x+PW&&ball.y>AI.y&&ball.y<AI.y+PH&&ball.vx>0;
  if(hitA){
    learnQ(1);
    const rel=(ball.y-(AI.y+PH/2))/(PH/2);
    ball.vx=-Math.min(10,Math.abs(ball.vx)*1.04);
    ball.vy=Math.max(-3.5,Math.min(3.5,rel*4));
    ball.x=AI.x-BR;
    ep++;eps=Math.max(0.02,eps*0.90);
  }

  // ── Paddle collision — back of AI paddle ─────────────────────────────
  const hitABack=ball.x-BR<AI.x+PW&&ball.x+BR>AI.x+PW&&ball.y>AI.y&&ball.y<AI.y+PH&&ball.vx<0;
  if(hitABack){
    learnQ(0.8); // reward AI for saving back rebound
    ball.vx=Math.abs(ball.vx);
    ball.x=AI.x+PW+BR;
    ep++;eps=Math.max(0.02,eps*0.95);
  }

  // ── Scoring ───────────────────────────────────────────────────────────
  const inGoal=ball.y>=GOAL_Y&&ball.y<=GOAL_Y+GOAL_H;
  if(ball.x<0&&inGoal&&!waiting&&!burstTimer){
    learnQ(-1);as++;aiW++;tRally+=rLen;rCount++;
    document.getElementById('as').textContent=as;
    setComm('AI scores! +1');
    spawnParticles(30,H/2,'#ff453a');
    flashTimer=20;flashColor='rgba(255,69,58,0.15)';
    burstTimer=80;pendingDir=1;
    ball.vx=0;ball.vy=0;ball.x=W/2;ball.y=H/2;
  }
  if(ball.x>W&&inGoal&&!waiting&&!burstTimer){
    learnQ(0.5);ps++;tRally+=rLen;rCount++;
    document.getElementById('ps').textContent=ps;
    setComm('You score! +1');
    spawnParticles(W-30,H/2,'#2997ff');
    flashTimer=20;flashColor='rgba(41,151,255,0.15)';
    burstTimer=80;pendingDir=-1;
    ball.vx=0;ball.vy=0;ball.x=W/2;ball.y=H/2;
  }
  // After burst finishes, start countdown
  if(burstTimer>0){
    burstTimer--;
    if(burstTimer===0) startCountdown(pendingDir);
  }

  // ── Update particles ──────────────────────────────────────────────────
  particles=particles.filter(p=>p.life>0);
  particles.forEach(p=>{p.x+=p.vx;p.y+=p.vy;p.vy+=0.15;p.life-=0.03;});

  // ── Draw ──────────────────────────────────────────────────────────────
  ctx.fillStyle='#0a0a0a';ctx.fillRect(0,0,W,H);

  // Screen flash on goal
  if(flashTimer>0){
    ctx.fillStyle=flashColor;
    ctx.fillRect(0,0,W,H);
    flashTimer--;
  }

  // Center line
  ctx.strokeStyle='rgba(255,255,255,0.04)';ctx.setLineDash([8,8]);
  ctx.beginPath();ctx.moveTo(W/2,0);ctx.lineTo(W/2,H);ctx.stroke();ctx.setLineDash([]);

  // Speed bar
  drawSpeedBar();

  // Goal glow
  const glP=ctx.createLinearGradient(0,0,40,0);
  glP.addColorStop(0,'rgba(41,151,255,0.1)');glP.addColorStop(1,'transparent');
  ctx.fillStyle=glP;ctx.fillRect(0,GOAL_Y,40,GOAL_H);
  const glA=ctx.createLinearGradient(W,0,W-40,0);
  glA.addColorStop(0,'rgba(255,69,58,0.1)');glA.addColorStop(1,'transparent');
  ctx.fillStyle=glA;ctx.fillRect(W-40,GOAL_Y,40,GOAL_H);

  // Goal walls
  drawGoalWalls(0,'#2c2c2e');
  drawGoalWalls(W-WALL_W,'#2c2c2e');

  // Ball trail
  ballTrail.forEach((t,i)=>{
    const alpha=(i/ballTrail.length)*0.35;
    const r=BR*(i/ballTrail.length)*0.9;
    ctx.fillStyle=`rgba(255,255,255,${alpha})`;
    ctx.beginPath();ctx.arc(t.x,t.y,r,0,Math.PI*2);ctx.fill();
  });

  // Particles
  particles.forEach(p=>{
    ctx.globalAlpha=p.life;
    ctx.fillStyle=p.color;
    ctx.beginPath();ctx.arc(p.x,p.y,3,0,Math.PI*2);ctx.fill();
  });
  ctx.globalAlpha=1;

  // Paddle glow when ball is close
  const distP=Math.abs(ball.x-(P.x+PW));
  const distA=Math.abs(ball.x-AI.x);
  const glowP=Math.max(0,1-(distP/200));
  const glowA=Math.max(0,1-(distA/200));
  drawPad(P.x,P.y,'#2997ff',glowP);
  drawPad(AI.x,AI.y,'#ff453a',glowA);

  // Ball
  ctx.fillStyle='#ffffff';ctx.beginPath();ctx.arc(ball.x,ball.y,BR,0,Math.PI*2);ctx.fill();

  // HUD
  const tot=ps+as,wr=tot>0?Math.round(aiW/tot*100):0;
  document.getElementById('ep').textContent=ep;
  document.getElementById('wr').textContent=wr+'%';
  document.getElementById('spd').textContent=ballSpd.toFixed(1);
  document.getElementById('react').textContent=lv<20?'Slow':lv<50?'Quick':'Fast';
  document.getElementById('pat').textContent=detectPat();
  document.getElementById('lvl').textContent=lv<20?'Rookie 🟡':lv<50?'Skilled 🟠':'Expert 🔴';

  ctimer++;
  if(ctimer%150===0){
    const pool=lv<20?cmts[0]:lv<50?cmts[1]:cmts[2];
    setComm(pool[Math.floor(Math.random()*pool.length)]);
  }
  updateQViz(state);
  aid=requestAnimationFrame(gameLoop);
}

document.getElementById('btn').addEventListener('click',()=>{
  if(running){
    cancelAnimationFrame(aid);running=false;
    document.getElementById('btn').textContent='Start';
    setComm('Paused.');
  }else{
    diff=document.getElementById('diff').value;
    if(ps===0&&as===0){P.y=H/2-PH/2;AI.y=H/2-PH/2;startCountdown(1);}
    running=true;
    document.getElementById('btn').textContent='Pause';
    gameLoop();
  }
});
</script>
</body></html>"""

components.html(PONG_HTML, height=860, scrolling=False)
