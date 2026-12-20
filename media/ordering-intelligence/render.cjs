const {spawn}=require('node:child_process')
const {once}=require('node:events')
const {draw}=require('./movie.cjs')
const [score,output]=process.argv.slice(2)
if(!score||!output)throw Error('Usage: node render.cjs score.wav film.mp4')
async function render(){
  const encoder=spawn('ffmpeg',[
    '-v','error','-nostdin','-y','-filter_threads','1','-threads','1',
    '-f','rawvideo','-pix_fmt','rgba','-s','1920x1080','-framerate','30','-i','pipe:0',
    '-i',score,'-vf','scale=out_color_matrix=bt709,format=yuv420p',
    '-c:v','libx264','-threads:v','1','-preset','veryfast','-crf','15',
    '-x264-params','lookahead-threads=1:sync-lookahead=0:rc-lookahead=6',
    '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
    '-af','volume=-2.2dB','-c:a','aac','-b:a','192k','-threads:a','1','-movflags','+faststart',
    '-metadata','title=Ordering Intelligence | From call to kitchen',
    '-metadata','artist=Liive',output
  ],{stdio:['pipe','ignore','inherit']})
  const exit=once(encoder,'close')
  for(let i=0;i<600;i++){
    const frame=draw(i/30)
    const rgba=frame.data()
    if(!encoder.stdin.write(rgba))await once(encoder.stdin,'drain')
    if(i%90===0)console.log('Frame',i,'of 600')
  }
  encoder.stdin.end()
  const [code]=await exit
  if(code!==0)throw Error('Encoder stopped: '+code)
}
render().catch(error=>{console.error(error);process.exit(1)})
