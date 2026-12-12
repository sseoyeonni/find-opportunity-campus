"""캠퍼스 화면의 HTML, CSS, JavaScript를 보관하는 파이썬 소스입니다."""

APP_CSS = r"""@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;600;700&family=Noto+Serif+KR:wght@500;600;700&display=swap');

.stApp{background:#f4f0e5;color:#213c30;font-family:'Noto Sans KR',sans-serif}
[data-testid="stMainBlockContainer"]{max-width:1220px;padding-top:2.7rem;padding-bottom:3rem}
[data-testid="stHeader"]{background:#f4f0e5eF}
[data-testid="stSidebar"]{border-right:1px solid #c4c9b6}
h1,h2,h3{font-family:'Noto Serif KR',serif!important;letter-spacing:-.04em!important}
h2{font-size:1.5rem!important}
h3{font-size:1.23rem!important}
.campus-header{display:flex;align-items:center;justify-content:space-between;gap:20px;padding:4px 0 18px;border-bottom:1px solid #213c30}
.campus-brand{font-family:'Noto Serif KR',serif;font-size:25px;font-weight:700;letter-spacing:-1px}
.campus-brand span{color:#a65136;margin-left:8px}
.campus-header-note{font:11px monospace;letter-spacing:1.5px;display:flex;align-items:center;gap:24px;color:#697166}
.campus-header-note span{font:12px 'Noto Sans KR',sans-serif;letter-spacing:0}
.campus-steps{display:flex;justify-content:space-between;align-items:center;gap:18px;border-top:1px solid #bfc6b1;border-bottom:1px solid #bfc6b1;padding:12px 0;margin:0 0 4px;font:500 13px 'Noto Serif KR',serif}
.campus-steps em{font-style:normal;color:#a65136;margin-right:6px}
[class*="st-key-opp_"]{border-bottom:1px solid #c4c9b6;padding:15px 0 20px!important;border-radius:0!important}
[class*="st-key-opp_"] [data-testid="stVerticalBlock"]{gap:.55rem}
[class*="st-key-opp_"] [data-testid="stHeadingWithActionElements"] h3{padding-top:0}
.stButton>button,.stDownloadButton>button,.stLinkButton>a{border-radius:2px!important}
[role="tablist"]{border-bottom:1px solid #a9b49c;gap:24px}
[role="tab"]{font-family:'Noto Serif KR',serif!important}
[data-testid="stExpander"]{border-radius:2px}
[data-testid="stCaptionContainer"]{color:#64705f}
@media(max-width:640px){
  [data-testid="stMainBlockContainer"]{padding:2.4rem 1rem 2rem}
  .campus-header{flex-wrap:wrap;gap:9px;padding-bottom:14px}
  .campus-brand{font-size:22px}
  .campus-header-note{font-size:10px;gap:16px}
  .campus-steps{font-size:11px;gap:6px}
  .campus-steps em{margin-right:2px}
  [role="tablist"]{gap:14px}
}
"""

CAMPUS_HTML = r"""<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>기회 캠퍼스</title><style>

    @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;600;700&family=Noto+Serif+KR:wght@500;600;700&display=swap');
    #campus-walk-demo{--paper:#f4f0e5;--ink:#213c30;--muted-ink:#697166;--line:#c4c9b6;--rust:#a65136;--wash:#e7eadb;--surface:#faf8ef;font-family:"Noto Sans KR",sans-serif;color:var(--ink);background:var(--paper);padding:24px 28px 26px;box-sizing:border-box;overflow:hidden}
    #campus-walk-demo *{box-sizing:border-box}
    #campus-walk-demo button{font:inherit;color:inherit;cursor:pointer}
    #campus-walk-demo button:focus-visible{outline:3px solid var(--rust);outline-offset:4px}
    #campus-walk-demo h1,#campus-walk-demo h2,#campus-walk-demo p{margin:0}
    #campus-walk-demo .cp-header{display:flex;align-items:center;justify-content:space-between;gap:18px;padding-bottom:16px;border-bottom:1px solid var(--ink)}
    #campus-walk-demo .cp-brand{border:0;background:none;padding:0;font-family:"Noto Serif KR",serif;font-size:23px;font-weight:700;letter-spacing:-1.2px}
    #campus-walk-demo .cp-brand span{color:var(--rust);font-family:monospace;margin-left:8px}
    #campus-walk-demo .cp-nav{display:flex;align-items:center;gap:16px;padding-right:78px}
    #campus-walk-demo .cp-nav button{border:0;background:none;padding:7px 0;font-size:12px;white-space:nowrap}
    #campus-walk-demo .cp-nav button[aria-pressed=true]{box-shadow:0 1px 0 var(--ink)}
    #campus-walk-demo .cp-demo{font-size:10px;letter-spacing:1px;border:1px solid var(--line);padding:3px 6px;white-space:nowrap;color:var(--muted-ink)}
    #campus-walk-demo .cp-experience{display:grid;grid-template-columns:210px minmax(0,1fr);gap:16px;align-items:center;padding:28px 0 20px}
    #campus-walk-demo .cp-eyebrow{font-family:monospace;font-size:10px;letter-spacing:2px;font-weight:600;color:var(--muted-ink);margin-bottom:17px}
    #campus-walk-demo h1{font-family:"Noto Serif KR",serif;font-size:34px;font-weight:600;line-height:1.5;letter-spacing:-1.8px}
    #campus-walk-demo .cp-redline{width:34px;height:2px;background:var(--rust);margin:17px 0}
    #campus-walk-demo .cp-lead{font-size:12px;line-height:1.9;color:var(--muted-ink);word-break:keep-all}
    #campus-walk-demo .cp-current{display:flex;align-items:center;gap:7px;margin-top:22px;font-size:11px;color:var(--muted-ink)}
    #campus-walk-demo .cp-current strong{font-weight:500;color:var(--ink)}
    #campus-walk-demo .cp-dot{height:6px;width:6px;background:var(--rust);display:inline-block}
    #campus-walk-demo .cp-map-area{min-width:0}
    #campus-walk-demo .cp-map{width:100%;position:relative;aspect-ratio:960/450;background:#e9ecdc;isolation:isolate}
    #campus-walk-demo canvas{display:block;width:100%;height:100%;image-rendering:pixelated}
    #campus-walk-demo .cp-building{position:absolute;appearance:none;border:0;background:transparent;padding:0;z-index:2;display:flex;justify-content:center;align-items:flex-start;-webkit-tap-highlight-color:transparent}
    #campus-walk-demo .cp-building-label{display:flex;flex-direction:column;gap:3px;align-items:center;background:var(--surface);border:1px solid var(--ink);padding:7px 13px;white-space:nowrap;box-shadow:3px 3px 0 #25392d20;transition:transform .15s,background .15s;font-size:12px;font-weight:600}
    #campus-walk-demo .cp-building-label small{font-size:10px;letter-spacing:.2px;color:var(--muted-ink);font-weight:400}
    #campus-walk-demo .cp-building:hover .cp-building-label{transform:translateY(-4px)}
    #campus-walk-demo .cp-building[aria-pressed=true] .cp-building-label{background:var(--ink);color:var(--surface)}
    #campus-walk-demo .cp-building[aria-pressed=true] small{color:#d2d9c9}
    #campus-walk-demo .cp-map-footer{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-top:10px;font-size:11px;color:var(--muted-ink);min-height:26px}
    #campus-walk-demo .cp-reset{border:0;border-bottom:1px solid var(--line);background:none;padding:4px 0;white-space:nowrap;font-size:11px!important}
    #campus-walk-demo .cp-stages{display:flex;border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:11px 0;gap:16px;margin-bottom:22px;align-items:center}
    #campus-walk-demo .cp-stages span{font-family:"Noto Serif KR",serif;font-size:12px;font-weight:600}
    #campus-walk-demo .cp-stages .cp-separator{flex:1;height:1px;background:var(--line)}
    #campus-walk-demo .cp-stages em{font-style:normal;color:var(--rust);margin-right:5px}
    #campus-walk-demo .cp-results-header{display:flex;justify-content:space-between;align-items:baseline;gap:12px;padding-bottom:12px;border-bottom:1px solid var(--ink)}
    #campus-walk-demo h2{font-family:"Noto Serif KR",serif;font-size:21px;letter-spacing:-.7px;font-weight:600}
    #campus-walk-demo .cp-results-header p{font-size:11px;color:var(--muted-ink)}
    #campus-walk-demo .cp-result{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:16px;padding:17px 4px;border-bottom:1px solid var(--line);animation:cp-appear .25s ease-out}
    #campus-walk-demo .cp-result h3{font-family:"Noto Serif KR",serif;font-size:17px;font-weight:600;line-height:1.6;letter-spacing:-.35px;margin:3px 0 6px}
    #campus-walk-demo .cp-kind{font-size:10px;letter-spacing:.4px;color:var(--rust)}
    #campus-walk-demo .cp-result p{font-size:11px;line-height:1.8;color:var(--muted-ink)}
    #campus-walk-demo .cp-result-actions{display:flex;gap:14px;align-items:center;font-size:11px;white-space:nowrap}
    #campus-walk-demo .cp-save{border:1px solid var(--ink);background:transparent;padding:6px 10px;border-radius:0;min-width:55px;font-size:11px!important}
    #campus-walk-demo .cp-save[aria-pressed=true]{background:var(--ink);color:var(--surface)}
    #campus-walk-demo .cp-empty{padding:28px 0;font-size:12px;color:var(--muted-ink)}
    #campus-walk-demo .cp-bottom{display:flex;justify-content:space-between;gap:16px;margin-top:16px;font-size:10px;color:var(--muted-ink);line-height:1.7}
    @keyframes cp-appear{from{transform:translateY(5px)}to{transform:translateY(0)}}
    @media(max-width:820px){#campus-walk-demo .cp-experience{grid-template-columns:175px minmax(0,1fr)}#campus-walk-demo h1{font-size:28px}#campus-walk-demo .cp-nav{padding-right:60px;gap:10px}#campus-walk-demo .cp-building-label{padding:5px 8px;font-size:11px}}
    @media(max-width:660px){#campus-walk-demo{padding:19px 17px}#campus-walk-demo .cp-header{flex-wrap:wrap;gap:9px}#campus-walk-demo .cp-brand{font-size:20px}#campus-walk-demo .cp-nav{padding-right:0;gap:17px;width:100%}#campus-walk-demo .cp-experience{grid-template-columns:1fr;padding-top:21px;gap:18px}#campus-walk-demo .cp-intro{display:grid;grid-template-columns:1fr 1fr;gap:8px 15px;align-items:end}#campus-walk-demo .cp-eyebrow{grid-column:1/-1;margin-bottom:1px}#campus-walk-demo h1{font-size:28px;line-height:1.5}#campus-walk-demo .cp-redline{display:none}#campus-walk-demo .cp-lead{font-size:11px}#campus-walk-demo .cp-current{grid-column:1/-1;margin-top:4px}#campus-walk-demo .cp-map{aspect-ratio:600/540}#campus-walk-demo .cp-building-label{font-size:12px;padding:6px 10px}#campus-walk-demo .cp-building-label small{font-size:11px}#campus-walk-demo .cp-stages{gap:9px}#campus-walk-demo .cp-stages span{font-size:11px;white-space:nowrap}#campus-walk-demo .cp-results-header{align-items:flex-start;flex-direction:column;gap:4px}#campus-walk-demo .cp-result{gap:10px;grid-template-columns:1fr}#campus-walk-demo .cp-result-actions{justify-content:flex-end}#campus-walk-demo .cp-bottom{flex-direction:column;gap:5px}#campus-walk-demo .cp-map-footer{font-size:11px}#campus-walk-demo .cp-save{min-height:36px}}
    @media(prefers-reduced-motion:reduce){#campus-walk-demo *{animation:none!important;transition:none!important}}
  
html,body{margin:0;padding:0;background:#f4f0e5;color:#213c30}
#campus-walk-demo{padding:0;overflow:visible;width:100%;min-width:0}
#campus-walk-demo .cp-experience{padding:24px 0 14px}
#campus-walk-demo .cp-intro{min-width:0}
#campus-walk-demo .cp-current{flex-wrap:wrap;line-height:1.9}
#campus-walk-demo .cp-current strong{overflow-wrap:anywhere}
#campus-walk-demo .cp-map-footer{line-height:1.8;flex-wrap:wrap}
#campus-walk-demo .cp-building-label small{font-size:11px}
@media(max-width:660px){#campus-walk-demo .cp-experience{grid-template-columns:minmax(0,1fr)}#campus-walk-demo .cp-intro{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}}
@media(max-width:420px){#campus-walk-demo .cp-intro{grid-template-columns:minmax(0,1fr)}#campus-walk-demo h1{font-size:28px}#campus-walk-demo .cp-lead{margin-top:5px}#campus-walk-demo .cp-building-label{padding:5px 7px;font-size:11px}#campus-walk-demo .cp-building-label small{font-size:10px}}
@media(pointer:coarse){#campus-walk-demo .cp-reset{min-height:44px}}

</style></head><body><div id="campus-walk-demo" aria-label="관심 분야 선택 캠퍼스">
<section class="cp-experience" aria-label="건물을 눌러 관심 분야를 고르는 캠퍼스">
    <div class="cp-intro">
      <p class="cp-eyebrow">OPPORTUNITY WALK / CAMPUS</p>
      <h1>다음 기회는,<br>어디에 있을까.</h1>
      <div class="cp-redline"></div>
      <p class="cp-lead">마음이 향하는 건물을 눌러보세요.<br>기존 조건에 분야를 더해 탐색해요.</p>
      <div class="cp-current"><span class="cp-dot" aria-hidden="true"></span>선택한 분야 <strong id="cp-selected">전체</strong></div>
    </div>
    <div class="cp-map-area" aria-label="캠퍼스 지도">
      <div class="cp-map">
        <canvas id="cp-world" width="960" height="450" role="img" aria-label="디자인관, 콘텐츠 도서관, 학생회관 사이를 이동하는 학생 캐릭터. 각 건물 버튼으로 분야를 선택할 수 있습니다."></canvas>
        <button type="button" class="cp-building" data-building="design" aria-pressed="false" aria-label="디자인관으로 이동해 디자인 분야 선택">
          <span class="cp-building-label">디자인관<small>디자인 · 예술</small></span>
        </button>
        <button type="button" class="cp-building" data-building="content" aria-pressed="false" aria-label="콘텐츠 도서관으로 이동해 콘텐츠 분야 선택">
          <span class="cp-building-label">콘텐츠 도서관<small>광고 · 영상 · 문학</small></span>
        </button>
        <button type="button" class="cp-building" data-building="activity" aria-pressed="false" aria-label="학생회관으로 이동해 대외활동 분야 선택">
          <span class="cp-building-label">학생회관<small>유형: 대외활동</small></span>
        </button>
      </div>
      <div class="cp-map-footer">
        <span id="cp-status" role="status" aria-live="polite">건물을 누르면 분야가 선택돼요.</span>
        <button type="button" class="cp-reset" data-action="home">분야 선택 해제 ↗</button>
      </div>
    </div>
  </section>

</div><script>

(function(){
    'use strict';
    var root=document.getElementById('campus-walk-demo');
    var canvas=root.querySelector('#cp-world'),ctx=canvas.getContext('2d');
    var status=root.querySelector('#cp-status'),selectedLabel=root.querySelector('#cp-selected');
    var names={all:'분야 미지정',design:'디자인 · 예술',content:'광고 · 콘텐츠',activity:'대외활동',custom:'직접 선택'};
    var buildingNames={design:'디자인관',content:'콘텐츠 도서관',activity:'학생회관'};
    var state={selected:'all',pace:'산책하듯',showPath:true};
    var W=960,H=450,compact=false,buildings={},position={x:480,y:402},route=[],frame=0,lastTime=0,walkTime=0,moving=false,pending='all',direction=1,hovered=null;
    var reduceMotion=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var frameHeight=0,awaiting=false,lastSentToken=null;
    function send(type,extra){window.parent.postMessage(Object.assign({isStreamlitMessage:true,type:type},extra||{}),'*');}
    function fitFrame(){var h=Math.ceil(root.getBoundingClientRect().height)+5;if(h!==frameHeight){frameHeight=h;send('streamlit:setFrameHeight',{height:h});}}
    function renderSelection(){
      root.querySelectorAll('[data-building]').forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.building===state.selected));});
    }
    function arrive(){
      moving=false;route=[];state.selected=pending;awaiting=true;renderSelection();
      selectedLabel.textContent=names[pending];
      status.textContent=pending==='all'?'분야 선택 해제 · 추천 조건에 반영하는 중…':buildingNames[pending]+' 도착 · 추천 조건에 반영하는 중…';
      draw();fitFrame();
      lastSentToken=Date.now().toString(36)+'-'+Math.random().toString(36).slice(2,12);
      send('streamlit:setComponentValue',{dataType:'json',value:{building:pending,token:lastSentToken}});
    }
    function rect(x,y,w,h,color){ctx.fillStyle=color;ctx.fillRect(Math.round(x),Math.round(y),Math.round(w),Math.round(h));}
    function tree(x,y,s){
      s=s||1;rect(x-4*s,y+16*s,8*s,23*s,'#826b43');rect(x-18*s,y-12*s,36*s,31*s,'#58794e');rect(x-25*s,y-3*s,50*s,19*s,'#58794e');rect(x-14*s,y-18*s,28*s,31*s,'#78955f');rect(x-20*s,y-7*s,34*s,20*s,'#78955f');rect(x-10*s,y-14*s,17*s,17*s,'#98ae72');rect(x+12*s,y+2*s,9*s,13*s,'#456641');
    }
    function bench(x,y){
      rect(x-23,y,46,5,'#9d744e');rect(x-23,y+8,46,5,'#b99060');rect(x-23,y+16,46,6,'#9d744e');rect(x-17,y+22,5,10,'#485a42');rect(x+13,y+22,5,10,'#485a42');
    }
    function lamp(x,y){
      rect(x-2,y,4,49,'#4b5d4a');rect(x-8,y-13,16,14,'#4b5d4a');rect(x-5,y-10,10,8,'#e8d799');rect(x-4,y-17,8,4,'#4b5d4a');rect(x-7,y+47,14,4,'#4b5d4a');
    }
    function flower(x,y,c){rect(x,y+3,2,6,'#638258');rect(x-3,y-2,8,5,c);rect(x,y-5,3,9,c);rect(x,y,2,2,'#f4dca0');}
    function windowPane(x,y,w,h){
      rect(x-3,y-3,w+6,h+6,'#7e795e');rect(x,y,w,h,'#a8bbb1');rect(x+3,y+3,w/2-5,h/2-4,'#cfdbcd');rect(x+w/2-1,y,3,h,'#e9dfc2');rect(x,y+h/2-1,w,3,'#e9dfc2');
    }
    function building(b,key){
      var x=b.x-b.w/2,y=b.y,w=b.w;
      rect(x+10,y+31,w+5,b.h+25,'#52674322');rect(x-7,y+b.h+22,w+14,13,'#c8c6a7');
      rect(x,y+34,w,b.h-12,'#cfbf96');rect(x+7,y+34,w-14,b.h-17,'#e7d9b9');
      if(key==='content'){
        rect(x-8,y+15,w+16,22,'#9a5b46');
        for(var i=0;i<7;i++)rect(x-8+i*13,y+15-i*3,w+16-i*26,4,'#b97c5a');
        rect(x-9,y+36,w+18,8,'#86543e');
        for(var j=0;j<4;j++){rect(x+14+j*(w-29)/3,y+56,9,b.h-34,'#f7eed4');rect(x+10+j*(w-29)/3,y+51,17,6,'#c7b690');}
        rect(b.x-15,y+b.h-17,30,39,'#536659');rect(b.x-11,y+b.h-12,22,34,'#2d453a');
        rect(b.x-25,y+39,50,10,'#ede2c7');
      }else{
        for(var k=0;k<9;k++){rect(x-12+k*8,y+8-k*3,w+24-k*16,5,key==='design'?'#ad6a4c':'#617c6c');}
        rect(x-13,y+15,w+26,10,key==='design'?'#995b42':'#49685a');
        rect(x-8,y+27,w+16,7,key==='design'?'#784d37':'#395344');
        for(var row=0;row<2;row++)for(var col=0;col<5;col++)rect(x+5+col*30,y+7+row*10,19,2,key==='design'?'#c48860':'#8aa08a');
        windowPane(x+15,y+54,31,37);windowPane(x+w-48,y+54,31,37);
        rect(b.x-17,y+b.h-17,34,39,'#7b7457');rect(b.x-12,y+b.h-12,24,34,'#405848');rect(b.x+6,y+b.h+3,3,3,'#d1b575');
        if(key==='design'){rect(x+17,y+b.h-9,22,16,'#a86b4d');flower(x+24,y+b.h-14,'#d2a174');flower(x+34,y+b.h-13,'#f0d6a2');}
        if(key==='activity'){rect(b.x-9,y+42,18,17,'#eeead4');rect(b.x-1,y+44,2,7,'#51684e');rect(b.x,y+49,5,2,'#51684e');}
      }
      rect(b.x-25,y+b.h+23,50,5,'#e0d8ba');rect(b.x-30,y+b.h+29,60,5,'#d0c8aa');
      if(key===state.selected||key===hovered){
        ctx.strokeStyle=key===state.selected?'#a65136':'#52674377';ctx.lineWidth=2;ctx.setLineDash([4,5]);ctx.strokeRect(x-10,y-7,w+20,b.h+47);ctx.setLineDash([]);
      }
    }
    function road(x,y,w,h){
      rect(x,y,w,h,'#ddd6b8');rect(x,y,w,3,'#c9c7a9');rect(x,y+h-3,w,3,'#f1e8ca');
      ctx.save();ctx.beginPath();ctx.rect(x,y,w,h);ctx.clip();
      for(var j=y+8;j<y+h;j+=12)for(var i=x+((Math.floor(j/12)%2)*15);i<x+w;i+=30){rect(i,j,24,1,'#c9c3a7');rect(i,j,1,8,'#c9c3a7');}
      ctx.restore();
    }
    function scene(){
      rect(0,0,W,H,'#e6e9d6');
      for(var i=0;i<130;i++){var x=(i*137+29)%W,y=(i*73+19)%H;rect(x,y,3+(i%3)*2,2,i%2?'#c9d4ae':'#d6dfc1');}
      if(compact){
        road(279,35,42,H-35);road(50,229,W-100,34);road(50,441,W-100,34);
        tree(48,58,1.3);tree(W-40,58,1.3);tree(45,H-68,1.1);tree(W-40,H-75,1.1);
        bench(110,H-49);bench(W-105,H-49);lamp(333,260);
      }else{
        road(30,326,W-60,38);road(W/2-20,326,40,H-326);road(125,246,34,80);road(461,262,38,64);road(798,246,34,80);
        for(var n=0;n<6;n++)tree(24+n*34,56+(n%2)*13,1.05);
        tree(330,90,1.4);tree(620,82,1.45);tree(914,70,1.2);tree(934,112,.9);tree(28,275,1.1);tree(903,277,1.1);
        bench(290,276);bench(653,280);lamp(326,278);lamp(653,330);
        rect(46,386,147,48,'#b8cfbd');rect(38,395,163,27,'#b8cfbd');rect(58,396,32,3,'#dbe4cd');rect(129,416,41,3,'#dbe4cd');
        for(var f=0;f<12;f++)flower(716+f*11,399+(f%3)*10,f%2?'#c89176':'#e4cd92');
        for(var q=0;q<5;q++){rect(721+q*27,430,4,16,'#917b57');if(q<4)rect(723+q*27,435,25,3,'#b5a17b');}
      }
      Object.keys(buildings).forEach(function(key){building(buildings[key],key);});
      if(state.showPath&&moving&&route.length){
        ctx.beginPath();ctx.moveTo(position.x,position.y);route.forEach(function(p){ctx.lineTo(p.x,p.y);});ctx.strokeStyle='#a6513677';ctx.lineWidth=3;ctx.setLineDash([3,8]);ctx.stroke();ctx.setLineDash([]);
      }
    }
    var pixels=[
      '....HHHHHH....','...HHHHHHHH...','...HHHHHHHH...','...HSSSSSSH...','...HSHSSHSH...','....SSSSSS....','.....SSSS.....','...GGWGGGG....','..GGGWWGGGG...','..SGGWWGGGS...','..SGGWWGGGS...','...GGGGGGG....','....TTTTT.....','....TTTTT.....','....TT.TT.....','....TT.TT.....','....TT.TT.....','...BBB.BBB....'
    ];
    function avatar(){
      var p=compact?2.2:2.45;var walk=moving?Math.floor(walkTime/135)%2:0;var colors={H:'#29362e',S:'#d6b28d',G:'#6c8660',W:'#f2ead1',T:'#565f4d',B:'#443e31'};
      rect(position.x-13,position.y-3,26,5,'#58644833');
      ctx.save();ctx.translate(Math.round(position.x),Math.round(position.y));ctx.scale(direction,1);
      for(var y=0;y<pixels.length;y++)for(var x=0;x<pixels[y].length;x++){var c=pixels[y][x];if(c!=='.'){var sx=0;if(y>13&&moving)sx=x<7?(walk?1:-1):(walk?-1:1);rect((x-7)*p+sx,(y-18)*p,p+0.1,p+0.1,colors[c]);}}
      ctx.restore();
      if(!moving&&state.selected!=='all'){rect(position.x-3,position.y-56,6,6,'#a65136');rect(position.x-1,position.y-50,2,3,'#a65136');}
    }
    function draw(){ctx.clearRect(0,0,W,H);scene();avatar();}
    function layout(){
      var wasCompact=compact;compact=root.querySelector('.cp-map').clientWidth<500;
      W=compact?600:960;H=compact?540:450;root.querySelector('.cp-map').style.aspectRatio=W+'/'+H;canvas.width=W;canvas.height=H;ctx.imageSmoothingEnabled=false;
      buildings=compact?{
        design:{x:150,y:71,w:154,h:125,door:{x:150,y:229}},
        content:{x:450,y:65,w:160,h:132,door:{x:450,y:232}},
        activity:{x:150,y:289,w:154,h:120,door:{x:150,y:442}}
      }:{
        design:{x:145,y:107,w:171,h:126,door:{x:145,y:283}},
        content:{x:480,y:87,w:193,h:152,door:{x:480,y:292}},
        activity:{x:815,y:108,w:173,h:126,door:{x:815,y:283}}
      };
      root.querySelectorAll('[data-building]').forEach(function(button){var b=buildings[button.dataset.building];button.style.left=((b.x-b.w/2-13)/W*100)+'%';button.style.top=((b.y-48)/H*100)+'%';button.style.width=((b.w+26)/W*100)+'%';button.style.height=((b.h+83)/H*100)+'%';});
      if(wasCompact!==compact||!moving){position=!buildings[state.selected]?{x:W/2,y:H-29}:{x:buildings[state.selected].door.x,y:buildings[state.selected].door.y};}
      if(moving){cancelAnimationFrame(frame);moving=false;go(pending);return;}
      draw();fitFrame();
    }
    function animate(t){
      var elapsed=lastTime?Math.min(t-lastTime,48):16;lastTime=t;walkTime+=elapsed;
      var speeds={'산책하듯':205,'경쾌하게':330};var distance=(speeds[state.pace]||205)*elapsed/1000;
      while(distance>0&&route.length){
        var target=route[0],dx=target.x-position.x,dy=target.y-position.y,len=Math.hypot(dx,dy);
        if(Math.abs(dx)>1)direction=dx<0?-1:1;
        if(len<=distance){position.x=target.x;position.y=target.y;route.shift();distance-=len;}
        else{position.x+=dx/len*distance;position.y+=dy/len*distance;distance=0;}
      }
      if(!route.length){arrive();return;}
      draw();frame=requestAnimationFrame(animate);
    }
    function go(key){
      cancelAnimationFrame(frame);pending=key;
      var target=key==='all'?{x:W/2,y:H-29}:buildings[key].door;
      if(reduceMotion){position={x:target.x,y:target.y};arrive();return;}
      var middle=compact?300:346;
      route=compact?[{x:middle,y:position.y},{x:middle,y:target.y},target]:[{x:position.x,y:middle},{x:target.x,y:middle},target];
      route=route.filter(function(p,i,a){var prev=i?a[i-1]:position;return Math.hypot(p.x-prev.x,p.y-prev.y)>1;});
      moving=true;lastTime=0;status.textContent=key==='all'?'캠퍼스 입구로 돌아가는 중…':buildingNames[key]+'으로 걷는 중…';
      frame=requestAnimationFrame(animate);
    }

    root.querySelectorAll('[data-building]').forEach(function(button){
      button.addEventListener('click',function(){go(button.dataset.building);});
      button.addEventListener('mouseenter',function(){hovered=button.dataset.building;draw();});
      button.addEventListener('mouseleave',function(){hovered=null;draw();});
    });
    root.querySelectorAll('[data-action="home"]').forEach(function(button){button.addEventListener('click',function(){go('all');});});
    window.addEventListener('message',function(event){
      if(event.source!==window.parent||!event.data||event.data.type!=='streamlit:render')return;
      var args=event.data.args||{},key=Object.prototype.hasOwnProperty.call(names,args.selected)?args.selected:'all';
      if(moving)return;
      if(awaiting&&args.ack!==lastSentToken)return;
      awaiting=false;state.selected=key;
      var fields=Array.isArray(args.fields)?args.fields:[];
      selectedLabel.textContent=fields.length?fields.join(' · '):key==='activity'?'대외활동 유형 · 분야 미지정':'분야 미지정';
      status.textContent=key==='custom'?'세부 조건에서 고른 관심 분야를 적용했어요.':key==='all'?'건물은 분야 바로 선택 · 다른 조건은 그대로 유지':(buildingNames[key]||'캠퍼스')+' 선택 · 아래 실제 공고에 반영했어요.';
      renderSelection();layout();
    });
    renderSelection();layout();
    var lastWidth=0;new ResizeObserver(function(entries){var width=Math.round(entries[0].contentRect.width);if(width!==lastWidth){lastWidth=width;layout();}fitFrame();}).observe(root);
    if(document.fonts)document.fonts.ready.then(fitFrame);
    send('streamlit:componentReady',{apiVersion:1});
})();

</script></body></html>
"""
