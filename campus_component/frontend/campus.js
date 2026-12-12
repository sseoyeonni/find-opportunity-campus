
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
