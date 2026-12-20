#import <AVFoundation/AVFoundation.h>
#import <Metal/Metal.h>
#import <CoreVideo/CoreVideo.h>
#import <Foundation/Foundation.h>
#import <ImageIO/ImageIO.h>
#include <unistd.h>
#include <cstdio>

static void check(bool pass, NSString *why){
    if(!pass){ fprintf(stderr,"%s\n",why.UTF8String); exit(2); }
}
static id<MTLDevice> gpu;
static id<MTLComputePipelineState> pipeline;
static id<MTLCommandQueue> commands;
static id<MTLTexture> atlas;
static CVMetalTextureCacheRef cache;
static void initRenderer(){
    gpu=MTLCreateSystemDefaultDevice();
    check(gpu!=nil,@"Metal is required");
    commands=[gpu newCommandQueue];
    NSMutableString *source=[NSMutableString string];
    NSError *error=nil;
    for(NSString *name in @[@"common",@"glass",@"counter",@"device",@"timeline"]){
        NSString *path=[name stringByAppendingString:@".metal"];
        NSString *part=[NSString stringWithContentsOfFile:path encoding:NSUTF8StringEncoding error:&error];
        check(part!=nil,error.description);
        [source appendFormat:@"\n#line 1 \"%@\"\n%@\n",path,part];
    }
    auto library=[gpu newLibraryWithSource:source options:nil error:&error];
    check(library!=nil,error.description);
    pipeline=[gpu newComputePipelineStateWithFunction:[library newFunctionWithName:@"film"] error:&error];
    check(pipeline!=nil,error.description);
    auto desc=[MTLTextureDescriptor texture2DDescriptorWithPixelFormat:MTLPixelFormatRGBA8Unorm width:4096 height:8192 mipmapped:NO];
    desc.storageMode=MTLStorageModeShared;
    desc.usage=MTLTextureUsageShaderRead;
    atlas=[gpu newTextureWithDescriptor:desc];
    NSData *pixels=[NSData dataWithContentsOfFile:@"atlas.rgba" options:NSDataReadingMappedIfSafe error:&error];
    check(pixels.length==4096*8192*4,@"Build the typography atlas first");
    [atlas replaceRegion:MTLRegionMake2D(0,0,4096,8192) mipmapLevel:0 withBytes:pixels.bytes bytesPerRow:4096*4];
    check(CVMetalTextureCacheCreate(NULL,NULL,gpu,NULL,&cache)==kCVReturnSuccess,@"No Metal cache");
}
static void frame(id<MTLTexture> tex,float time){
    id<MTLCommandBuffer> cmd=[commands commandBuffer];
    id<MTLComputeCommandEncoder> enc=[cmd computeCommandEncoder];
    [enc setComputePipelineState:pipeline];
    [enc setTexture:tex atIndex:0];
    [enc setTexture:atlas atIndex:1];
    [enc setBytes:&time length:sizeof(time) atIndex:0];
    [enc dispatchThreads:MTLSizeMake(tex.width,tex.height,1) threadsPerThreadgroup:MTLSizeMake(16,8,1)];
    [enc endEncoding]; [cmd commit]; [cmd waitUntilCompleted];
    check(cmd.status==MTLCommandBufferStatusCompleted,cmd.error.description);
}
static void still(int width,float t,NSString *file){
    int height=width*9/16;
    auto d=[MTLTextureDescriptor texture2DDescriptorWithPixelFormat:MTLPixelFormatBGRA8Unorm width:width height:height mipmapped:NO];
    d.usage=MTLTextureUsageShaderWrite; d.storageMode=MTLStorageModeShared;
    auto tex=[gpu newTextureWithDescriptor:d]; frame(tex,t);
    NSMutableData *data=[NSMutableData dataWithLength:width*height*4];
    [tex getBytes:data.mutableBytes bytesPerRow:width*4 fromRegion:MTLRegionMake2D(0,0,width,height) mipmapLevel:0];
    auto provider=CGDataProviderCreateWithCFData((__bridge CFDataRef)data);
    auto rgb=CGColorSpaceCreateWithName(kCGColorSpaceSRGB);
    auto image=CGImageCreate(width,height,8,32,width*4,rgb,kCGBitmapByteOrder32Little|kCGImageAlphaNoneSkipFirst,provider,nullptr,false,kCGRenderingIntentDefault);
    auto dst=CGImageDestinationCreateWithURL((__bridge CFURLRef)[NSURL fileURLWithPath:file],CFSTR("public.jpeg"),1,nil);
    CGImageDestinationAddImage(dst,image,(__bridge CFDictionaryRef)@{(__bridge NSString*)kCGImageDestinationLossyCompressionQuality:@.96});
    check(CGImageDestinationFinalize(dst),@"Preview failed");
    CFRelease(dst);CGImageRelease(image);CGColorSpaceRelease(rgb);CGDataProviderRelease(provider);
}
#include "encode.h"

int main(int argc,char **argv){
    @autoreleasepool {
        check(argc>3,@"Use still width times... or movie width fps");
        @autoreleasepool { initRenderer(); }
        const int width=atoi(argv[2]);
        if(!strcmp(argv[1],"movie")) encode(width,atoi(argv[3]));
        else for(int i=3;i<argc;i++)@autoreleasepool{
            still(width,atof(argv[i]),[NSString stringWithFormat:@"frame%d.jpg",i-3]);
        }
        CFRelease(cache);
    }
}
