# LangChain MCP Adapters 快速入門範例

## 📖 `run_example()` 函數詳細解析

### 🎯 函數目的
這個函數是整個快速入門範例的主要執行函數，展示如何使用 LangChain MCP Adapters 將 MCP 工具整合到 LangGraph 代理中。

### 🔄 執行流程

#### 1. 初始化和歡迎訊息 (第62-63行)
```python
print("🚀 Starting LangChain MCP Adapters Quickstart Example")
print("=" * 60)
```
- 顯示程式開始執行的歡迎訊息

#### 2. API 配置檢查 (第65-77行)
```python
if not os.getenv("OPENAI_API_KEY"):
    print("⚠️  Warning: OPENAI_API_KEY not found in environment variables")
    # 顯示配置範例...
```
- 檢查是否設定了 `OPENAI_API_KEY` 環境變數
- 如果沒有設定，會顯示警告訊息和設定範例
- 支援多種 OpenAI 相容的端點（OpenAI、Ollama、LM Studio）

#### 3. 主要執行邏輯 (第79-119行)

**A. 建立代理和客戶端** (第80-81行)
```python
agent, client = await make_graph()
```
調用 `make_graph()` 函數建立：
- MCP 客戶端（連接到數學服務器）
- LangGraph 代理（整合 MCP 工具和 LLM）

**B. 準備測試問題** (第83-89行)
```python
test_questions = [
    "What is 15 + 27?",
    "Calculate 8 * 9 and then subtract 5", 
    "What is 2 to the power of 8?",
    "Divide 144 by 12"
]
```
定義了4個數學問題來測試 MCP 工具的功能

**C. 執行測試（如果有 API Key）** (第91-111行)
```python
if os.getenv("OPENAI_API_KEY"):
    for question in test_questions:
        # 使用代理串流回應
        async for chunk in agent.astream(...):
            # 處理回應...
```

**串流處理詳解：**
- 使用 `agent.astream()` 進行非同步串流通信
- 傳入訊息格式：`{"messages": [("human", question)]}`
- 設定執行緒 ID：`{"configurable": {"thread_id": "test"}}`
- 逐塊處理回應，提取代理的最終答案

**D. 清理資源** (第113-114行)
```python
await client.close()
```
關閉 MCP 客戶端連接

#### 4. 錯誤處理 (第116-119行)
```python
except Exception as e:
    print(f"❌ Error setting up the example: {str(e)}")
```
- 捕捉所有異常並顯示錯誤訊息
- 提供故障排除指引

### 🔗 與其他函數的關係

```
main.py 啟動
    ↓
load_dotenv 載入環境變數
    ↓
asyncio.run(main)
    ↓
run_example()
    ↓
make_graph()
    ├── MultiServerMCPClient 建立
    ├── ChatOpenAI 模型建立
    └── create_react_agent 建立代理
    ↓
測試問題循環
    ↓
agent.astream 串流執行
    ↓
顯示結果
    ↓
client.close 清理
```

### 🎯 核心概念展示

1. **MCP 工具整合**：展示如何將 MCP 服務器的工具整合到 LangChain 中
2. **串流對話**：使用非同步串流與 AI 代理對話
3. **錯誤處理**：優雅地處理配置錯誤和執行時錯誤
4. **多端點支援**：支援各種 OpenAI 相容的 API 端點

這個函數是整個 LangChain ↔ MCP 橋接功能的完整示範，從連接 MCP 服務器到與 AI 代理對話，展示了完整的工作流程。

## 🛡️ 安全性說明

### 保護 API Key 和敏感資訊

1. **使用 .env 文件**：所有敏感資訊都存放在 `.env` 文件中
2. **.gitignore 保護**：`.env` 文件已加入 `.gitignore`，不會被推送到 GitHub
3. **範例文件**：`.env.example` 提供設定範本，但不包含真實 credentials
4. **環境變數檢查**：程式會檢查必要的環境變數是否設定

### Git 安全性檢查清單

- ✅ `.gitignore` 已創建並包含 `.env`
- ✅ `.env.example` 僅包含範例，無真實 credentials  
- ✅ 所有敏感資訊都通過環境變數載入
- ✅ 程式碼中無硬編碼的 API keys 或密碼

### 建議的 Git 工作流程

```bash
# 初始化 git (如果需要)
git init

# 檢查 .gitignore 是否正常工作
git status  # .env 不應該出現在待提交列表中

# 安全提交
git add .
git commit -m "Add LangChain MCP Adapters quickstart example"

# 推送到遠端倉庫 (credentials 不會被推送)
git remote add origin <your-repo-url>
git push -u origin main
```

這樣可以確保你的 API keys 和其他敏感資訊不會意外洩露到 GitHub 上。