struct Camera {
    float2 focus,center;
    float zoom,yaw,pitch,roll;
};
float2 plane(float2 p,Camera cam){
    float cy=cos(cam.yaw),sy=sin(cam.yaw),cx=cos(cam.pitch),sx=sin(cam.pitch);
    float3 right=float3(cy,0,-sy),up=float3(sy*sx,cx,cy*sx);
    float3 n=cross(right,up);
    float3 target=cam.focus.x*right+cam.focus.y*up;
    const float lens=2250.;
    float2 aim=target.xy*(lens/(lens+target.z));
    float3 ray=float3(rot(p-cam.center,-cam.roll)/cam.zoom+aim,lens);
    float3 surface=ray*(lens*n.z/max(40.,dot(ray,n)))-float3(0,0,lens);
    return float2(dot(surface,right),dot(surface,up));
}
float3 hardware(Sheet a,float3 bg,float2 p,float t,Camera cam,bool mobile){
    float2 uv=plane(p,cam);
    float2 size=mobile?float2(300,610):float2(690,440);
    float radius=mobile?78.:29.;
    float gap=mobile?18.:31.;
    float d=sd(uv,size,radius),bezel=d-gap;
    float2 slip=float2(-sin(cam.yaw),sin(cam.pitch))*(mobile?25.:31.);
    float back=sd(uv-slip,size+gap+7.,radius+gap+7.);
    float feather=.69/cam.zoom;
    float shadow=sd(uv-float2(14,62),size+gap,radius+gap);
    float3 c=bg*(1.-.62*exp(-max(shadow,0.)/74.));
    if(min(back,bezel)>10.)return c;
    float2 n=normalize(uv-clamp(uv,radius-size,size-radius)+.0001);
    float coord=dot(uv,float2(.71,.86))*.0042+t*.36;
    float key=sin(coord+dot(n,float2(1.3,2.5)));
    float3 silver=float3(.57,.65,.78)*(.46+.28*key+.53*bell(key/.37))+.11;
    c=mix(c,silver*(.48+.34*bell((back+2.)/2.)),cover(back,feather));
    float3 edge=silver*(.59+.73*bell((bezel-4.8)/1.55)+.61*bell((bezel-.7)/.68));
    c=mix(c,edge,cover(bezel-7.,feather));
    float shine=bell((uv.x+uv.y*.48-560.*sin(t*.88))/250.);
    float3 frame=float3(.017,.02,.035)+.124*shine+.34*bell((bezel+1.4)/.86)*silver;
    c=mix(c,frame,cover(bezel,feather));
    if(d<feather){
        float3 front=mobile?wallpaper(a,uv,t):kitchen(a,uv,t);
        float beam=uv.x+.48*uv.y-990.*sin((t-6.)*.81);
        front=mix(front,float3(1.),.088*bell(beam/252.)+.036*bell((beam+280.)/49.));
        c=mix(c,front,cover(d,feather));
    }
    return c;
}
float3 tablet(Sheet a,float3 c,float2 p,float t){
    float pull=ease(5.69,7.86,t),push=ease(9.5,11.28,t);
    float intro=1.-arrive(3.94,1.5,t),exit=ease(12.19,13.48,t);
    Camera cam;
    cam.focus=mix(float2(99,-92),float2(0),pull)+float2(221,122)*push;
    cam.center=float2(-1440.*exit*exit,57.*intro-77.*exit);
    cam.zoom=(3.01+1.08*intro-.054*(t-4.))*(1.-pull)+pull*(.987+.028*(t-8.)+.44*push)-.74*exit;
    cam.pitch=-.21*(1.-pull)-.035-.12*push+.18*exit;
    cam.yaw=.29-.21*pull-.26*push-.45*exit;
    cam.roll=-.069-.094*intro+.049*pull+.063*push-.22*exit;
    return hardware(a,c,p,t,cam,false);
}
