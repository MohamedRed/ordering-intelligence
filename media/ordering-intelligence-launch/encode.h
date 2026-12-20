// The GPU writes directly to a recycled pixel buffer. Keep one frame in flight.
static void encode(int width,int rate){
    int height=width*9/16;
    NSError *error=nil;
    NSURL *url=[NSURL fileURLWithPath:@"picture.mov"];
    AVAssetWriter *writer=[AVAssetWriter assetWriterWithURL:url fileType:AVFileTypeQuickTimeMovie error:&error];
    check(writer!=nil,error.description);
    NSDictionary *settings=@{
        AVVideoCodecKey:AVVideoCodecTypeH264,AVVideoWidthKey:@(width),AVVideoHeightKey:@(height),
        AVVideoColorPropertiesKey:@{AVVideoColorPrimariesKey:AVVideoColorPrimaries_ITU_R_709_2,
            AVVideoTransferFunctionKey:AVVideoTransferFunction_ITU_R_709_2,AVVideoYCbCrMatrixKey:AVVideoYCbCrMatrix_ITU_R_709_2},
        AVVideoCompressionPropertiesKey:@{AVVideoAverageBitRateKey:@(width==3840?56000000:13500000),
            AVVideoExpectedSourceFrameRateKey:@(rate),AVVideoMaxKeyFrameIntervalKey:@(rate),
            AVVideoProfileLevelKey:AVVideoProfileLevelH264HighAutoLevel}
    };
    auto input=[AVAssetWriterInput assetWriterInputWithMediaType:AVMediaTypeVideo outputSettings:settings];
    input.expectsMediaDataInRealTime=NO;
    NSDictionary *attrs=@{(id)kCVPixelBufferPixelFormatTypeKey:@(kCVPixelFormatType_32BGRA),
        (id)kCVPixelBufferWidthKey:@(width),(id)kCVPixelBufferHeightKey:@(height),
        (id)kCVPixelBufferMetalCompatibilityKey:@YES,(id)kCVPixelBufferIOSurfacePropertiesKey:@{}};
    auto pool=[AVAssetWriterInputPixelBufferAdaptor assetWriterInputPixelBufferAdaptorWithAssetWriterInput:input sourcePixelBufferAttributes:attrs];
    check([writer canAddInput:input],@"Video format unsupported");
    [writer addInput:input];check([writer startWriting],writer.error.description);
    [writer startSessionAtSourceTime:kCMTimeZero];
    for(int i=0;i<20*rate;i++)@autoreleasepool{
        while(!input.readyForMoreMediaData){
            check(writer.status==AVAssetWriterStatusWriting,writer.error.description);
            usleep(5000);
        }
        CVPixelBufferRef pb=NULL;CVMetalTextureRef tex=NULL;
        check(CVPixelBufferPoolCreatePixelBuffer(NULL,pool.pixelBufferPool,&pb)==kCVReturnSuccess,@"Pixel buffer failed");
        check(CVMetalTextureCacheCreateTextureFromImage(NULL,cache,pb,nil,MTLPixelFormatBGRA8Unorm,width,height,0,&tex)==kCVReturnSuccess,@"No surface");
        frame(CVMetalTextureGetTexture(tex),float(i)/rate);
        check([pool appendPixelBuffer:pb withPresentationTime:CMTimeMake(i,rate)],writer.error.description);
        CFRelease(tex);CVPixelBufferRelease(pb);
        if(i%rate==0){fprintf(stderr,"%d/20s rendered\n",i/rate);CVMetalTextureCacheFlush(cache,0);}
        // Leave space between command buffers for foreground work.
        usleep(15000);
    }
    [writer endSessionAtSourceTime:CMTimeMake(20,1)];[input markAsFinished];
    dispatch_semaphore_t done=dispatch_semaphore_create(0);
    [writer finishWritingWithCompletionHandler:^{dispatch_semaphore_signal(done);}];
    dispatch_semaphore_wait(done,DISPATCH_TIME_FOREVER);
    check(writer.status==AVAssetWriterStatusCompleted,writer.error.description);
}
