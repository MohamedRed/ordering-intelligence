const {c,box,text,icon,group}=require('./draw.cjs')
const ink='#13151e',soft='#696d7f',blue='#4c47dc'
function list(){
  box(0,0,448,880,0,'#f3f4f8')
  text('Orders',48,94,49,ink,600,-.054)
  icon('search',356,59,33,soft)
  const rows=[['042','19:27','2 × Margherita'],['041','19:23','1 × Diavola','Confirmed'],['040','19:18','3 × Marinara','Ready for pickup']]
  rows.forEach(([id,time,order,state],i)=>{
    let y=154+i*195
    if(!i)box(21,y,405,173,24,'#e6e7fe','#b6b9fc',1.6)
    text('#'+id,52,y+53,33,i?ink:blue,600)
    text(time,391,y+51,23,soft,400,-.018,'right')
    text(order,52,y+97,25,ink,400)
    if(i)text(state,52,y+140,22,i===1?blue:'#118564')
  })
}
function detail(image){
  box(0,0,1380,880,0,'#fff')
  list()
  text('Order #042',513,110,57,ink,600,-.056)
  icon('call',514,146,29,soft)
  text('AI phone order',556,171,27,soft,400)
  icon('bag',1082,145,30,ink)
  text('Pickup at 19:42',1311,171,29,ink,500,-.03,'right')
  c.save()
  c.beginPath();c.roundRect(515,249,198,198,30);c.clip()
  c.drawImage(image,515,249,198,198);c.restore()
  text('2 × Margherita',750,320,47,ink,600,-.048)
  text('€24.00',1311,319,38,ink,500,-.034,'right')
  text('Total',515,638,33,soft)
  text('€24.00',1311,638,48,ink,600,-.046,'right')
  ;['Pending','Confirmed','Ready for pickup'].forEach((status,i)=>{
    let color=[blue,blue,'#067558'][i]
    let y=i*100
    text(status,1980,y+51,28,color,500,-.03,'right')
    text(status,1430,y+87,22,color)
    group(1,1400,350+i*100,1,()=>{
      if(i===2)icon('check',151,28,44,'white',2.4)
      text(['Confirm order','Mark ready','Ready for pickup'][i],310+(i===2?25:0),61,34,'white',500,-.033,'center')
    })
  })
  group(1,1400,700,1,()=>{
    box(0,0,300,71,16,'#edeeff')
    text('One without basil',22,47,32,'#4843c8',500,-.026)
  })
}
module.exports=detail
