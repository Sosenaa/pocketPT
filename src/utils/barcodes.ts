export function validProductBarcode(value: string) {
  if (![8, 12, 13, 14].includes(value.length) || !/^\d+$/.test(value)) return false;
  const sum = value.slice(0, -1).split("").reverse().reduce((total, digit, index) => total + Number(digit) * (index % 2 === 0 ? 3 : 1), 0);
  return (sum + Number(value.at(-1))) % 10 === 0;
}
