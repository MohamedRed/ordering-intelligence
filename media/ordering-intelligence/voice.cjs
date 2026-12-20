const {c,group,grad,glow,icon,text,ease,pop,box,}=require('./studio.cjs')
function words(now,line,starts,y,col){
  c.font='500 121px "Helvetica Neue"';c.letterSpacing='-5.8px'
  let x=960-c.measureText(line).width/2
  let previous=''
  line.split(' ').forEach((word,i)=>{
    let dx=c.measureText(previous).width
    let k=pop(starts[i],starts[i]+.66,now)
    group(k,x+dx,y+48*(1-k),1,()=>text(word,0,0,121,col,500,-.048))
    previous+=word+' '
  })
}

function call(t){

  let fade=ease(3.67,4.09,t)
  group(1-fade,960-230*fade,470-40*fade,1+.011*t-.09*fade,()=>{
    c.translate(-960,-470)
    let k=pop(0,.6,t)
    group(k,797,161-12*k,1,()=>{
      icon('call',0,-1,35,'#b0adff',2)
      text('Pickup call',54,28,34,'#e4e4ef',500,-.025)
      text('00:0'+Math.floor(t),238,28,30,'#a4a5c2',400,-.04,'left','Menlo')
    })
    words(t,'Two Margheritas.',[.12,.64],382,'#fafaff')
    words(t,'One without basil.',[1.65,2.04,2.62],518,grad(360,0,1530,0,'#afbfff','#ebeaff','#bcabff'))
  })
}
function ticket(){
  const ink='#16161a',mid='#575764'
  c.save()
  c.shadowColor='#00000099';c.shadowBlur=50;c.shadowOffsetY=26
  c.beginPath();c.moveTo(0,0);c.lineTo(630,0);c.lineTo(630,766)
  for(let i=630;i>0;i-=15){c.lineTo(i-7.5,775);c.lineTo(i-15,766)}
  c.closePath()
  c.fillStyle=grad(0,0,630,777,'#d6d6e2','#fbfaf6','#f4f4ef','#e2e2df');c.fill()
  c.restore()
  function mono(s,x,y,size,weight=400,align='left',col=ink){
    text(s,x,y,size,col,weight,-.043,align,'Menlo')
  }
  function dash(y){
    c.save();c.setLineDash([9,8]);c.strokeStyle='#959499';c.lineWidth=1.9
    c.beginPath();c.moveTo(48,y);c.lineTo(582,y);c.stroke();c.restore()
  }
  text('Order #042',45,134,69,ink,600,-.055)
  mono('Pickup',48,192,29,400,'left',mid)
  mono('19:27',580,192,29,400,'right',mid)
  dash(231)
  mono('1 × Margherita',48,307,33,700);mono('€12',581,307,33,400,'right')
  mono('1 × Margherita',48,387,33,700);mono('€12',581,387,33,400,'right')
  box(120,414,186,49,5,'#dad7ff')
  mono('No basil',133,448,29,700,'left','#352b86')
  dash(511)
  text('Total',47,592,48,ink,500)
  text('€24.00',582,592,48,ink,600,-.045,'right')
  let n=62
  for(let x=138;x<488;){
    n=(n*13+23)%127
    let w=[2,3,7,5,2][n%5]
    box(x,649,w,55,0,ink);x+=w+2+n%4
  }
}
function print(t){
  const arrive=ease(4.05,4.65,t),exit=ease(7.38,8.45,t)
  let slide=pop(4.03,4.98,t)
  group(arrive*(1-exit),164-320*exit,0,1,()=>{
    text('From call',0,486+55*(1-slide),134,'#f8f8ff',500,-.056)
    let k=pop(4.46,5.48,t)
    group(k,0,626+64*(1-k),1,()=>text('to kitchen.',0,0,134,
      grad(0,0,640,0,'#abbaff','#e5dfff'),500,-.056))
  })
  let p=pop(3.81,4.94,t)
  group(arrive*(1-exit),1390+280*(1-p)+315*exit,123+40*(1-p)-8*(t-5),.96+.024*(t-4),()=>{
    glow(0,120,620,380,'#96adff38')
    box(-376,-14,752,34,17,'#121321','#64647e',2)
    box(-355,-4,710,13,7,'#040408')
    c.save();c.beginPath();c.rect(-375,1,750,980);c.clip()
    let feed=ease(4.08,5.98,t)
    group(1,-315,-780*(1-feed),1,ticket)
    box(-315,1,630,79,0,grad(0,0,0,80,'#070920b0','#32324e20','#14142400'))
    c.restore()
  },-.09+.027*(t-4)+exit*.13)
}
module.exports={call,print}
