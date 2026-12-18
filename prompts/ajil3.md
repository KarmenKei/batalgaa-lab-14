# Ажил 3. Эвдэрсэн локаторыг солих

2026-12-18 · OpenAI Codex · GPT-6

## Оролт

Лабораторийн Ажил 3-аас авсан хүсэлт

> эвдэрсэн #loginBtn локаторын оронд шинэ локатор санал болго, итгэлцлийн үндэслэлээ тайлбарла

`demo-v2.html` файлын бүтэн эх

```html
<!DOCTYPE html>
<html lang="mn">
<head><meta charset="utf-8"><title>Нэвтрэх — v2 (шинэчилсэн дизайн)</title></head>
<body>
  <header><h1>Тавтай морил</h1></header>
  <main>
    <form class="auth-form">
      <div class="field"><input name="user_email" type="email" placeholder="И-мэйл хаяг"></div>
      <div class="field"><input name="user_password" type="password" placeholder="Нууц үг"></div>
      <button class="btn btn-primary" type="submit">Нэвтрэх</button>
    </form>
  </main>
</body>
</html>
```

## Хариулт

`page.locator('form.auth-form button[type="submit"]')` гэж сонгоно. Шинэ хуудсанд нэвтрэх маягт нь `auth-form` ангитай бөгөөд дотор нь өгөгдөл илгээх ганц товч байна. Хуучин товчийн “Нэвтрэх” нэр хадгалагдсан. Иймээс энэ хувилбар дээр зөв товчийг зааж байгаа гэдэгт итгэх үндэслэлтэй. Гэхдээ маягтын анги солигдох, өөр илгээх товч нэмэгдэхэд сонголт эвдэрч болно.

Товч дарахаасаа өмнө олдсон элементийн тоо нэг, хүртээмжийн нэр нь “Нэвтрэх” болохыг шалгана. Ингэснээр өөр товч санамсаргүй дарах эрсдэлийг бууруулна. Хоёр хувилбарт нийтлэг хувилбар нь `page.getByRole('button', { name: 'Нэвтрэх', exact: true })` юм.
