import test from "node:test";
import assert from "node:assert/strict";
import zxing from "@zxing/library";

// Generate standards-based test bars in memory, then exercise the real decoder
// used by the camera. No camera permission, external product or provider needed.
const left = ["0001101", "0011001", "0010011", "0111101", "0100011", "0110001", "0101111", "0111011", "0110111", "0001011"];
const alternate = ["0100111", "0110011", "0011011", "0100001", "0011101", "0111001", "0000101", "0010001", "0001001", "0010111"];
const parity = ["LLLLLL", "LLGLGG", "LLGGLG", "LLGGGL", "LGLLGG", "LGGLLG", "LGGGLL", "LGLGLG", "LGLGGL", "LGGLGL"];
const right = digit => left[Number(digit)].replace(/[01]/g, bit => bit === "0" ? "1" : "0");

function image(code) {
  const eight = code.length === 8;
  const ean = code.length === 12 ? `0${code}` : code;
  const first = eight ? code.slice(0, 4).split("").map(digit => left[Number(digit)]).join("")
    : ean.slice(1, 7).split("").map((digit, index) => (parity[Number(ean[0])][index] === "L" ? left : alternate)[Number(digit)]).join("");
  const last = (eight ? code.slice(4) : ean.slice(7)).split("").map(right).join("");
  const bits = `00000000000000101${first}01010${last}10100000000000000`;
  const scale = 3, width = bits.length * scale, height = 150;
  const pixels = new Uint8ClampedArray(width * height);
  for (let y = 0; y < height; y++) for (let x = 0; x < width; x++) pixels[y * width + x] = bits[Math.floor(x / scale)] === "1" ? 0 : 255;
  return new zxing.BinaryBitmap(new zxing.HybridBinarizer(new zxing.RGBLuminanceSource(pixels, width, height)));
}

for (const [format, code] of [[zxing.BarcodeFormat.EAN_13, "5901234123457"], [zxing.BarcodeFormat.EAN_8, "96385074"], [zxing.BarcodeFormat.UPC_A, "036000291452"]]) {
  test(`camera decoder reads ${zxing.BarcodeFormat[format]}`, () => {
    const decoder = new zxing.MultiFormatReader();
    const result = decoder.decode(image(code), new Map([[zxing.DecodeHintType.POSSIBLE_FORMATS, [format]]]));
    assert.equal(result.getText(), code);
    assert.equal(result.getBarcodeFormat(), format);
  });
}
