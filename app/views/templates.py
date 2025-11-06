"""
Templates - HTML 模板
包含应用的静态 HTML 内容
"""


def get_index_html() -> str:
    """
    返回首页的 HTML 内容
    """
    return """
    <!DOCTYPE html>
    <html lang="zh-CN">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>FastAPI MVC 示例</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            body {
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                padding: 20px;
            }
            .container {
                background: white;
                border-radius: 12px;
                box-shadow: 0 10px 40px rgba(0, 0, 0, 0.1);
                padding: 40px;
                max-width: 600px;
                width: 100%;
            }
            h1 {
                color: #333;
                margin-bottom: 10px;
                font-size: 2em;
            }
            .subtitle {
                color: #666;
                margin-bottom: 10px;
            }
            .mvc-info {
                background: #f0f4ff;
                padding: 12px;
                border-radius: 6px;
                margin-bottom: 30px;
                font-size: 0.9em;
                color: #555;
            }
            .mvc-info strong {
                color: #667eea;
            }
            .input-group {
                margin-bottom: 20px;
            }
            label {
                display: block;
                color: #555;
                margin-bottom: 8px;
                font-weight: 500;
            }
            input {
                width: 100%;
                padding: 12px 15px;
                border: 2px solid #e0e0e0;
                border-radius: 6px;
                font-size: 16px;
                transition: border-color 0.3s;
            }
            input:focus {
                outline: none;
                border-color: #667eea;
            }
            button {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                border: none;
                padding: 12px 30px;
                border-radius: 6px;
                font-size: 16px;
                font-weight: 600;
                cursor: pointer;
                transition: transform 0.2s, box-shadow 0.2s;
                width: 100%;
            }
            button:hover {
                transform: translateY(-2px);
                box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
            }
            button:active {
                transform: translateY(0);
            }
            .result {
                margin-top: 30px;
                padding: 20px;
                background: #f8f9fa;
                border-radius: 8px;
                border-left: 4px solid #667eea;
                display: none;
            }
            .result.show {
                display: block;
                animation: slideIn 0.3s ease-out;
            }
            @keyframes slideIn {
                from {
                    opacity: 0;
                    transform: translateY(-10px);
                }
                to {
                    opacity: 1;
                    transform: translateY(0);
                }
            }
            .result-title {
                color: #333;
                font-weight: 600;
                margin-bottom: 10px;
            }
            .result-content {
                color: #555;
                line-height: 1.6;
            }
            code {
                background: #e9ecef;
                padding: 2px 6px;
                border-radius: 3px;
                font-family: 'Courier New', monospace;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🚀 FastAPI MVC 示例</h1>
            <p class="subtitle">采用 MVC 架构的 FastAPI 应用</p>

            <div class="mvc-info">
                <strong>MVC 架构说明：</strong><br>
                • <strong>Model</strong>: app/models/ - 数据模型定义<br>
                • <strong>View</strong>: app/views/ - 视图模板<br>
                • <strong>Controller</strong>: app/controllers/ - 业务逻辑控制器
            </div>

            <div class="input-group">
                <label for="nameInput">请输入你的名字：</label>
                <input type="text" id="nameInput" placeholder="输入名字" value="World">
            </div>

            <button onclick="callAPI()">调用 API</button>

            <div id="result" class="result">
                <div class="result-title">API 响应结果：</div>
                <div class="result-content" id="resultContent"></div>
            </div>
        </div>

        <script>
            async function callAPI() {
                const name = document.getElementById('nameInput').value || 'World';
                const resultDiv = document.getElementById('result');
                const resultContent = document.getElementById('resultContent');

                try {
                    const response = await fetch(`/api/hello?name=${encodeURIComponent(name)}`);
                    const data = await response.json();

                    resultContent.innerHTML = `
                        <p><strong>消息：</strong> ${data.message}</p>
                        <p><strong>状态：</strong> ${data.status}</p>
                        <p style="margin-top: 10px; font-size: 0.9em; color: #666;">
                            <strong>请求 URL：</strong> <code>/api/hello?name=${name}</code>
                        </p>
                    `;
                    resultDiv.classList.add('show');
                } catch (error) {
                    resultContent.innerHTML = `<p style="color: #dc3545;">请求失败：${error.message}</p>`;
                    resultDiv.classList.add('show');
                }
            }

            // 支持回车键提交
            document.getElementById('nameInput').addEventListener('keypress', function(e) {
                if (e.key === 'Enter') {
                    callAPI();
                }
            });
        </script>
    </body>
    </html>
    """
