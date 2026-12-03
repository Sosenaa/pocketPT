import { useEffect, useRef, useState } from "react";
import type { IScannerControls } from "@zxing/browser";
import { validProductBarcode } from "../utils/barcodes";

export default function BarcodeScanner({ onDetected, onClose, onError }: {
  onDetected: (code: string) => void; onClose: () => void; onError: (message: string) => void;
}) {
  const video = useRef<HTMLVideoElement>(null);
  const callbacks = useRef({ onDetected, onClose, onError });
  const [ready, setReady] = useState(false);
  useEffect(() => { callbacks.current = { onDetected, onClose, onError }; }, [onDetected, onClose, onError]);
  useEffect(() => {
    let cancelled = false;
    let stream: MediaStream | null = null;
    let controls: IScannerControls | null = null;
    let timer: ReturnType<typeof setTimeout> | undefined;
    function stop() {
      cancelled = true; clearTimeout(timer); controls?.stop();
      stream?.getTracks().forEach(track => track.stop());
    }
    function hidden() { if (document.hidden) { stop(); callbacks.current.onClose(); } }
    document.addEventListener("visibilitychange", hidden);
    async function start() {
      try {
        if (!window.isSecureContext || !navigator.mediaDevices?.getUserMedia) {
          throw new Error("Camera scanning needs HTTPS. Open the deployed website or type the barcode below.");
        }
        const [{ BrowserMultiFormatReader }, { BarcodeFormat, DecodeHintType }] = await Promise.all([
          import("@zxing/browser"), import("@zxing/library"),
        ]);
        if (cancelled) return;
        stream = await navigator.mediaDevices.getUserMedia({ audio: false,
          video: { facingMode: { ideal: "environment" }, width: { ideal: 1280 }, height: { ideal: 720 } } });
        if (cancelled || !video.current) { stop(); return; }
        const hints = new Map([[DecodeHintType.POSSIBLE_FORMATS, [BarcodeFormat.EAN_13, BarcodeFormat.EAN_8, BarcodeFormat.UPC_A, BarcodeFormat.ITF]]]);
        const reader = new BrowserMultiFormatReader(hints, { delayBetweenScanAttempts: 250, delayBetweenScanSuccess: 500 });
        controls = await reader.decodeFromStream(stream, video.current, (result, _error, scanControls) => {
          if (cancelled || !result) return;
          const code = result.getText();
          if (!validProductBarcode(code)) return;
          scanControls.stop(); stop(); callbacks.current.onDetected(code);
        });
        if (cancelled) { stop(); return; }
        setReady(true);
        timer = setTimeout(() => { stop(); callbacks.current.onError("No barcode detected yet. Try brighter light, move the pack further away, or type its numbers."); }, 60000);
      } catch (error) {
        if (cancelled) return;
        stop();
        const name = error instanceof Error ? error.name : "";
        callbacks.current.onError(name === "NotAllowedError" ? "Camera access was blocked. Allow it in your browser or type the barcode below."
          : name === "NotFoundError" ? "No camera was found. You can type the barcode below."
          : name === "NotReadableError" ? "The camera is busy. Close other camera apps or type the barcode."
          : error instanceof Error ? error.message : "Could not start the camera. You can type the barcode below.");
      }
    }
    void start();
    return () => { stop(); document.removeEventListener("visibilitychange", hidden); };
  }, []);
  return <section className="pt-barcode-camera" aria-label="Barcode camera scanner">
    <p role="status">{ready ? "Point the rear camera at the full barcode. Hold steady in good light." : "Starting camera…"}</p>
    <video ref={video} autoPlay muted playsInline aria-label="Live barcode camera preview" />
    <p className="pt-panel-footnote">Images stay on your device. Only the barcode number is looked up.</p>
    <button type="button" className="pt-settings-secondary" onClick={onClose}>Stop camera</button>
  </section>;
}
