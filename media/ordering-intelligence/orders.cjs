const {c,group,grad,glow,icon,text,ease,pop,ramp,box,mix}=require('./studio.cjs')
const main='#f4f5fa',sub='#a3a5b5',edge='#ffffff1b'
const states=['Pending','Confirmed','Ready']
const colors=['#f7c887','#9bbaff','#85e7cc']
const hair=(x,y,w)=>box(x,y,w,1.4,0,edge)
function state(index,x,y){
  const color=colors[index]
  const w=[164,197,142][index]
  box(x-w,y,w,53,27,color+'14',color+'40')
  icon(index===0?'time':'check',x-w+17,y+13,26,color,2)
  text(states[index],x-w+52,y+36,27,color,500,-.02)
}
function inbox(status){
  text('Orders',59,97,53,main,600,-.045)
  icon('search',468,59,39,sub)
  box(55,137,82,53,26,'#f1f1f8')
  text('All',95,173,28,'#161620',500,-.02,'center')
  text('Group orders',163,173,27,sub)
  text('Delivery',361,173,27,sub)
  const rows=[
    ['042','2 × Margherita','19:27',status],
    ['041','1 × Diavola','19:25',1],
    ['040','3 × Marinara','19:21',2]
  ]
  rows.forEach(([id,summary,time,s],i)=>{
    const y=228+i*183
    if(i===0)box(30,y,503,160,23,grad(30,y,510,y+130,'#34344d','#26263b'),'#7979b3',1.5)
    if(i===1)hair(58,y+168,439)
    text('#'+id,61,y+62,37,i===0?main:'#cacbd6',600,-.035)
    text(time,499,y+58,25,sub,400,-.02,'right')
    text(summary,62,y+118,27,i===0?'#e4e6f4':sub)
    text(states[s],499,y+118,26,colors[s],500,-.025,'right')
  })
}
function order(status,t){
  text('Order #042',635,113,59,main,600,-.049)
  state(status,1460,65)
  icon('call',638,160,30,sub)
  text('Phone',683,186,29,sub)
  icon('bag',814,159,31,sub)
  text('Pickup',859,186,29,sub)
  hair(636,232,824)
  for(let i=0;i<2;i++){
    let y=285+i*91
    box(636,y,57,57,14,'#ffffff0c','#ffffff27',1.5)
    text('1',665,y+40,31,'#eeeef7',500,-.02,'center')
    text('Margherita',721,y+41,38,main,500)
    text('€12.00',1460,y+41,35,main,400,-.02,'right')
  }
  text('No basil',721,477,31,'#bab5ff',500,-.02)
  hair(636,536,824)
  text('Total',636,617,38,main,500)
  text('€24.00',1460,617,42,main,600,-.035,'right')
  const down=(a)=>ease(a-.105,a,t)*(1-ease(a,a+.15,t))
  const hit=down(9.93)+down(12.31)
  if(status<2){
    text('Cancel order',636,742,29,sub)
    group(1,1292,731,1-.05*hit,()=>{
      glow(5,10,260,98,'#7471ff38')
      box(-168,-49,336,98,20,grad(0,-49,0,49,'#9994ff','#6d64eb'),'#b5b6ff',1.6)
      text(status===0?'Confirm order':'Mark as ready',-18,11,33,'white',600,-.025,'center')
      icon(status===0?'arrow':'check',100,-17,35,main,2)
    })
  }else{
    let k=pop(12.32,12.78,t)
    group(k,636,680+25*(1-k),1,()=>{
      box(0,0,824,98,20,'#1b3434','#35564f',1.3)
      icon('message',29,28,41,colors[2])
      text('Ready for pickup',91,61,34,colors[2],500,-.022)
      icon('check',747,29,40,colors[2],2)
    })
  }
}
function cursor(t){
  let arrive=ease(8.62,9.79,t),leave=ease(12.34,12.91,t)
  let hover=ease(10.01,10.7,t)*(1-ease(11.55,12.23,t))
  let x=mix(1070,1404,arrive)-155*hover+100*leave
  let y=mix(976,755,arrive)-65*Math.sin(arrive*Math.PI)-92*hover+160*leave
  group(arrive*(1-leave),x,y,1,()=>{
    for(let click of [9.93,12.31]){
      const p=ramp(click,click+.46,t)
      if(p>0&&p<1){
        c.beginPath();c.arc(0,0,8+p*69,0,2*Math.PI)
        c.strokeStyle='rgba(255,255,255,'+(.69*(1-p))+')';c.lineWidth=3;c.stroke()
      }
    }
    c.shadowColor='#000000aa';c.shadowBlur=10;c.shadowOffsetY=4
    c.beginPath();c.moveTo(0,0);c.lineTo(3,48);c.lineTo(15,36);c.lineTo(25,56)
    c.lineTo(35,51);c.lineTo(24,32);c.lineTo(41,30);c.closePath()
    c.fillStyle='#0b0b10';c.fill();c.strokeStyle='white';c.lineJoin='round';c.lineWidth=3.5;c.stroke()
  })
}
function orders(t){
  let enter=ease(7.53,8.64,t),end=ease(13.12,14.06,t)
  let zoom=ease(10.05,11.68,t)
  let status=t<9.96?0:t<12.34?1:2
  group(enter*(1-end),960,540+810*(1-enter)-790*end,
    .82+.23*enter+.096*zoom+.078*end,()=>{
    const left=562*zoom
    c.translate(-766-left/2,-424)
    c.shadowColor='#010108c9';c.shadowBlur=66;c.shadowOffsetY=34
    box(left,0,1532-left,848,42,'#13141b')
    c.shadowColor='transparent'
    box(left,0,1532-left,848,42,grad(0,5,1420,870,'#252632','#181921','#14151d'),'#ffffff40',2)
    c.save();c.clip()
    group(1-zoom,0,0,1,()=>{
      box(562,0,1.6,848,0,edge)
      inbox(status)
    })
    order(status,t);cursor(t)
    c.restore()
  },-.045*(1-enter)+.022*end)
}
module.exports={orders}
