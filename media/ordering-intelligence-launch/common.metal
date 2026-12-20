#include <metal_stdlib>
using namespace metal;
typedef texture2d<float,access::sample> Sheet;
constexpr sampler sourceFilter(coord::normalized,address::clamp_to_edge,filter::linear);
float ease(float a,float b,float t){
    float u=saturate((t-a)/(b-a));
    return u*u*u*(10.f+u*(-15.f+u*6.f));
}
float arrive(float start,float duration,float t){
    float u=1.f-saturate((t-start)/duration);
    return 1.f-u*u*u*u;
}
float2 rot(float2 q,float a){
    float s=sin(a),c=cos(a);
    return float2(c*q.x-s*q.y,s*q.x+c*q.y);
}
float sd(float2 p,float2 size,float radius){
    float2 d=abs(p)-size+radius;
    return length(max(d,0.f))+min(max(d.x,d.y),0.f)-radius;
}
float bell(float a){return exp(-a*a);}
float cover(float d,float w=0.65f){return 1.f-smoothstep(-w,w,d);}
float4 readAt(Sheet a,float2 p,float4 rect){
    if(any(p<0.f)||any(p>=rect.zw))return float4(0);
    return a.sample(sourceFilter,(p+rect.xy)/float2(2048,4096),level(0.f));
}
float3 over(float3 c,float4 item,float alpha=1.f){
    return c*(1.f-item.w*alpha)+item.xyz*alpha;
}
float3 typeAt(float3 c,Sheet a,float2 p,float2 pos,float4 r,float z,float alpha){
    return over(c,readAt(a,(p-pos)/z+r.zw*.5f,r),alpha);
}
float3 space(float2 p,float t,float light){
    float2 v=rot(p/1000.f,-.27f);
    float3 c=float3(.018,.022,.044);
    c+=float3(.036,.045,.116)*bell(length(v*float2(.95,1.65)));
    c+=float3(.085,.066,.235)*bell((v.y-.4+.13*sin(v.x*4.+t*.5))/.42)*bell(v.x+.3);
    c+=float3(.052,.125,.295)*bell(length((v-float2(.73,-.4))*float2(1.48,2.3)));
    c+=light*(float3(.21,.225,.43)*bell(length((v+float2(.58,.25))*float2(1.08,2.)))+
              float3(.16,.24,.48)*bell(length((v-float2(.56,.4))*float2(1.31,1.9))));
    return c;
}
