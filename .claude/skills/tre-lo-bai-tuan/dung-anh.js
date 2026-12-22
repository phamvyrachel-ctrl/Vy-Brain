// Dựng ảnh TRE™ cùng Vy từ mau-anh.html.
// Cách dùng: node dung-anh.js <tep-ra.png> "<dòng nhỏ>" "<câu chính, *chữ nhấn*, | để xuống dòng>" [reel | ảnh-thật.jpg] ["vị trí cắt, ví dụ 50% 30%"]
// Ảnh HEIC từ iPhone: đổi sang JPG trước.
const path = require('path');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');

(async () => {
  const [tepRa, nhan, cau, kieu = '', vitri = ''] = process.argv.slice(2);
  if (!tepRa || !cau) throw new Error('Thiếu tệp ra hoặc câu chính');
  const kho = kieu === 'reel' ? 'reel' : '';
  const anh = kieu && !kho ? pathToFileURL(path.resolve(kieu)).href : '';
  const url = pathToFileURL(path.join(__dirname, 'mau-anh.html'));
  url.search = new URLSearchParams({ nhan, cau, kho, anh, vitri });

  const trinhDuyet = await chromium.launch();
  try {
    const trang = await trinhDuyet.newPage({
      viewport: { width: 1080, height: kho ? 1920 : 1350 },
    });
    await trang.goto(url.href, { waitUntil: 'networkidle' });
    const loi = await trang.evaluate(async (coAnh) => {
      await document.fonts.ready;
      if (coAnh && !document.getElementById('anh').naturalWidth) return 'Không mở được ảnh thật';
      const phong = [...document.fonts].filter((f) => f.status === 'loaded').map((f) => f.family);
      if (new Set(phong).size < 2) return 'Chưa tải được phông chữ';
      const { offsetTop, offsetHeight } = document.getElementById('cau');
      return offsetTop + offsetHeight > (coAnh ? 1025 : 860) ? 'Câu chính quá dài, chạm đường kẻ vàng' : '';
    }, Boolean(anh));
    if (loi) throw new Error(loi);
    await trang.screenshot({ path: tepRa });
  } finally {
    await trinhDuyet.close();
  }
})().catch((loi) => {
  console.error(loi.message);
  process.exit(1);
});
