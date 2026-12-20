const {c,group,grad,glow,icon,text,ease,pop,box,logo}=require('./studio.cjs')
const {ribbon}=require('./light.cjs')
function device(){
  c.shadowColor='#000000bc';c.shadowBlur=70;c.shadowOffsetY=47
  box(-536,0,1072,2260,160,'#010207')
  c.shadowColor='transparent'
  box(-536,0,1072,2260,160,grad(-535,0,534,0,'#545664','#ecebf6','#73747a','#d5d3d9','#595960','#fafaff','#424655'),'#c5c5d5',2)
  box(-531,5,1062,2250,156,grad(0,0,0,170,'#e0e0e7','#26262a','#262732','#bcbcc4','#5a5b63'))
  box(-523,13,1046,2234,149,'#030305','#e4e6f0',1.5)
  box(-497,38,994,2185,125,grad(0,0,420,1180,'#171d3e','#424197','#131536','#111229'))
  c.save();c.clip()
  glow(-290,590,780,700,'#8880ffac')
  glow(390,215,570,840,'#3561eaad')
  glow(-216,1028,790,520,'#172344d9')
}
function lockscreen(t){
  group(.55,-960,1070,1,()=>ribbon(t*.75,0,1.8,.75))
  c.restore()
  box(-147,71,294,80,40,'#030305')
  box(79,91,40,40,20,'#0b0b12')
  glow(97,109,14,14,'#212b56dc')
  for(let i=0;i<4;i++)box(234+i*10,118-i*6,7,10+i*6,2,'white')
  icon('wifi',282,91,44,'white',2.3)
  box(337,100,57,28,7,null,'#ffffffbb',2.2)
  box(341,104,48,20,4,'white');box(397,108,4,12,2,'#ffffffb0')
  text('19:42',0,470,229,'#f8f7ff',500,-.055,'center')
}
function notification(t){
  let p=pop(14.05,14.92,t)
  let bob=Math.sin((t-14.05)*9)*Math.exp(-5*(t-14.05))
  group(p,0,652-123*(1-p)+28*bob,.78+.22*p,()=>{
    c.shadowColor='#11133166';c.shadowBlur=50;c.shadowOffsetY=20
    box(-456,-93,912,186,56,grad(-450,-93,420,93,'#f7f6fff5','#e4e6fff1'),'#ffffffcc',1.2)
    c.shadowColor='transparent'
    box(-419,-52,104,104,29,grad(0,-52,0,52,'#7e79ff','#5346dc'))
    icon('message',-401,-35,67,'white',1.65)
    text('Order #042',-281,-12,38,'#121222',600,-.03)
    text('now',412,-12,31,'#656578',400,-.015,'right')
    text('Your order is ready for pickup.',-281,43,39,'#24243a',400,-.024)
  })
}
function phone(t){
  let p=ease(13.09,14.15,t),q=ease(16.04,17.03,t)
  group(p*(1-q),960,134+995*(1-p)-52*(t-14)+1060*q,.92+.044*(t-13.1),()=>{
    device();lockscreen(t);notification(t)
  },.115*(1-p)-.029+.014*(t-14)-q*.12)
}
function outro(t){
  const p=pop(16.66,17.6,t)
  group(p,960,483+93*(1-p),.948+.052*p+.006*(t-17.5),()=>{
    text('Ordering Intelligence',0,0,143,grad(0,-120,0,10,'#ffffff','#e6e7fc'),500,-.059,'center')
    const k=pop(17.13,18.02,t)
    group(k,-122,89+24*(1-k),1,()=>{
      text('by',0,45,43,'#a7a8ba',400,-.035)
      logo(81,0,164,'#f6f6fd')
    })
  })
}
module.exports={phone,outro}
