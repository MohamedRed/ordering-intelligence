const {orders}=require('./orders.cjs')
const {phone,outro}=require('./pickup.cjs')
const {canvas,finish}=require('./studio.cjs')
const {backdrop}=require('./light.cjs')
const {call,print}=require('./voice.cjs')
function draw(t){
  backdrop(t)
  if(t<4.32)call(t)
  if(t>3.72&&t<8.45)print(t)
  if(t>7.53&&t<14.1)orders(t)
  if(t>13.09&&t<17.05)phone(t)
  if(t>16.48)outro(t)
  finish()
  return canvas
}
module.exports={draw}
