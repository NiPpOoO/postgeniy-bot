async function generatePosts() {
    const photo1 = document.getElementById('photo1').files[0];
    const photo2 = document.getElementById('photo2').files[0];
    const keywords = document.getElementById('keywords').value.trim();

    if (!photo1 || !photo2 || !keywords) {
        alert("Загрузи оба фото и введи 3 ключевых слова!");
        return;
    }

    const formData = new FormData();
    formData.append('photos', photo1);
    formData.append('photos', photo2);
    formData.append('keywords', keywords);

    const resultDiv = document.getElementById('result');
    resultDiv.innerHTML = "<p>Генерирую посты... (20–60 секунд)</p>";

    try {
        const response = await fetch('/generate_posts', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (data.error) {
            resultDiv.innerHTML = `<p style="color:red">Ошибка: ${data.error}</p>`;
            return;
        }

        let html = '<h2>✅ Готовые посты:</h2>';
        data.posts.forEach((post, i) => {
            html += `
                <div class="post">
                    <strong>Пост ${i+1}:</strong><br>
                    ${post.text}<br><br>
                    <small>Визуал: ${post.visual}</small><br><br>
                    <button onclick="publishPost('${post.text.replace(/'/g, "\\'").replace(/"/g, '\\"')}')">📤 Опубликовать в Telegram</button>
                </div>`;
        });
        resultDiv.innerHTML = html;
    } catch (err) {
        resultDiv.innerHTML = '<p style="color:red">Ошибка соединения</p>';
    }
}

function publishPost(text) {
    if (window.Telegram && window.Telegram.WebApp) {
        window.Telegram.WebApp.sendData(text);
        alert("✅ Пост отправлен в чат с ботом!");
    } else {
        alert("Пост готов:\n\n" + text);
    }
}