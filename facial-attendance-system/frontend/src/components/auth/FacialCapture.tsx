import React, { useEffect, useRef } from 'react';

const FacialCapture = ({ onCapture }) => {
    const videoRef = useRef(null);
    const canvasRef = useRef(null);

    useEffect(() => {
        const video = videoRef.current;

        navigator.mediaDevices.getUserMedia({ video: true })
            .then(stream => {
                video.srcObject = stream;
                video.play();
            })
            .catch(err => {
                console.error("Error accessing webcam: ", err);
            });

        return () => {
            const tracks = video.srcObject.getTracks();
            tracks.forEach(track => track.stop());
        };
    }, []);

    const handleCapture = () => {
        const canvas = canvasRef.current;
        const video = videoRef.current;

        canvas.width = video.videoWidth;
        canvas.height = video.videoHeight;
        canvas.getContext('2d').drawImage(video, 0, 0);
        const imageData = canvas.toDataURL('image/png');
        onCapture(imageData);
    };

    return (
        <div>
            <video ref={videoRef} width="400" height="300" />
            <canvas ref={canvasRef} style={{ display: 'none' }} />
            <button onClick={handleCapture}>Capture</button>
        </div>
    );
};

export default FacialCapture;