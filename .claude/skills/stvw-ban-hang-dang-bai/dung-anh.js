// Dựng ảnh bài bán hàng từ mau-anh.html, khổ 1080x1350.
// Cách dùng: node dung-anh.js <tep-ra.png> <phu|khung|"khung cao"|"the kem"|"the xanh"|noi|"noi the"|"sap cam"|"sap la"|"sap cam logo"|"sap la logo"> <anh-that.jpg, thẻ chữ thì ghi "-"> "<dòng nhỏ>" "<câu chính, *chữ nhấn*, | để xuống dòng>" ["vị trí cắt, ví dụ 50% 30%"]
const path = require('path');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');

(async () => {
  const [tepRa, kieu, anh, nhan, cau, vitri = '50% 50%'] = process.argv.slice(2);
  if (!cau || !['phu', 'khung', 'khung cao', 'the kem', 'the xanh', 'noi', 'noi the', 'sap cam', 'sap la', 'sap cam logo', 'sap la logo'].includes(kieu)) throw new Error('Thiếu tham số, xem cách dùng ở đầu tệp');
  const laThe = kieu.split(' ').includes('the');
  const url = pathToFileURL(path.join(__dirname, 'mau-anh.html'));
  url.search = new URLSearchParams({ kieu, nhan, cau, vitri });
  if (!laThe) url.searchParams.set('anh', pathToFileURL(path.resolve(anh)).href);

  const trinhDuyet = await chromium.launch();
  try {
    const trang = await trinhDuyet.newPage({ viewport: { width: 1080, height: 1350 } });
    await trang.goto(url.href, { waitUntil: 'networkidle' });
    const loi = await trang.evaluate(async ({ kieu, laThe }) => {
      await document.fonts.ready;
      if (!laThe && !document.getElementById('anh').naturalWidth) return 'Không mở được ảnh thật';
      const phong = [...document.fonts].filter((f) => f.status === 'loaded').map((f) => f.family);
      if (new Set(phong).size < 2) return 'Chưa tải được phông chữ';
      const day = document.getElementById('chu').getBoundingClientRect().bottom;
      if (kieu.includes('logo') && !document.getElementById('logo').naturalWidth) return 'Không mở được logo';
      return day > (kieu === 'phu' ? 230 : kieu.startsWith('sap') ? 392 : kieu === 'noi' ? 335 : kieu === 'noi the' ? 1275 : laThe ? 1140 : kieu === 'khung cao' ? 1290 : 1230) ? 'Câu chính quá dài' : '';
    }, { kieu, laThe });
    if (loi) throw new Error(loi);
    await trang.screenshot({ path: tepRa });
  } finally {
    await trinhDuyet.close();
  }
})().catch((loi) => {
  console.error(loi.message);
  process.exit(1);
});
