float3 pickup(Sheet a,float3 c,float2 p,float t){
    float e=arrive(12.78,1.66,t),out=ease(15.97,16.92,t);
    Camera cam;
    cam.focus=float2(0,-183);
    cam.center=float2(417.+810.*(1.-e)+170.*out,-17.+593.*(1.-e)+1270.*out);
    cam.zoom=0.94+.021*(t-13.)-.18*out;
    cam.pitch=-.11+.18*(1.-e)+.49*out;
    cam.yaw=-.301+.051*(t-14.)-.4*(1.-e);
    cam.roll=.095-.028*(t-13.)+.25*(1.-e)+.22*out;
    c=hardware(a,c,p,t,cam,true);
    float alpha=1.-ease(16.03,16.59,t);
    float k=arrive(13.83,.75,t);
    if(k>0.){
        float z=(.78+.22*k+.034*bell((t-14.12)/.13))*(1.+.012*(t-14.));
        float2 q=rot(p-cam.center-float2(-60,212.*k-65.+40.*(1.-k)),cam.roll*.66)/z;
        float shadow=sd(q-float2(0,20),float2(367,77),40.);
        c*=1.-.37*k*exp(-max(0.,shadow)/27.);
        c=typeAt(c,a,q,float2(0),float4(650,1840,750,159),1.,k);
    }
    for(int i=0;i<2;i++){
        float r=arrive(13.23+.33*i,.95,t);
        float2 o=float2(-765,-100.+146.*i+47.*(1.-r)-66.*out);
        c=over(c,readAt(a,p-o+float2(0,101),float4(620,1430+155*i,844,155)),r*alpha);
    }
    return c;
}
float3 scene(Sheet a,float2 p,float t){
    float3 c=space(p,t,ease(3.6,4.3,t)*(1.-ease(16.,16.86,t)));
    if(t<4.19)c=voice(a,c,p,t);
    if(t>3.94&&t<13.47){
        float m=ease(3.96,4.26,t+.00012*p.x);
        c=mix(c,tablet(a,c,p,t),m);
    }
    if(t<4.45)c+=float3(.48,.61,.87)*bell((t-4.077+.00012*p.x)/.092);
    if(t>=12.78&&t<16.84)c=pickup(a,c,p,t);
    if(t>16.31){
        float3 back=space(p,t,0.);
        c=mix(c,brand(a,back,p,t),ease(16.37,16.75,t));
    }
    return c;
}
kernel void film(texture2d<float,access::write> out [[texture(0)]],
                 Sheet a [[texture(1)]],constant float &t [[buffer(0)]],
                 uint2 tid [[thread_position_in_grid]]){
    float2 p=(float2(tid)+.5f)*(1920.f/float(out.get_width()))-float2(960,540);
    // Integrate over a 150-degree shutter during fast camera moves.
    bool travel=t<1.36||(t>3.62&&t<4.85)||(t>5.77&&t<7.82)||
                (t>9.65&&t<11.3)||(t>12.22&&t<13.89)||(t>16.&&t<17.4);
    int count=travel?4:1;
    float3 c=0.;
    for(int j=0;j<count;j++){
        float dt=((j+.5)/float(count)-.5)*.00694;
        c+=scene(a,p,max(t+dt,0.));
    }
    c/=float(count);
    float noise=fract(52.982*fract(dot(float2(tid),float2(.06711056,.00583715))))-.5;
    c+=.009*noise;
    out.write(float4(saturate(c),1.),tid);
}
