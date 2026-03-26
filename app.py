import gradio as gr
from downloader import download_video
import os

def process_download(url, format_type):
    """
    接收介面傳來的操作，並回傳處理進度訊息
    """
    if not url or "http" not in url:
        return "⚠️ 請輸入有效的影片網址"
        
    # 將檔案下載到目前工作目錄下的 downloads 資料夾
    output_dir = os.path.join(os.getcwd(), "downloads")
    
    # Gradio 可以使用 generator 來回傳進度訊息
    yield "⏳ 正在擷取影片資訊與下載中，這可能需要一點時間..."
    
    # 呼叫我們實作的下載邏輯
    success, msg = download_video(url, output_dir=output_dir, format_type=format_type)
    
    if success:
        yield f"✅ {msg}\n📁 檔案儲存於: {output_dir}"
    else:
        yield f"❌ {msg}"

# 建立 Gradio UI
with gr.Blocks(title="YouTube 下載工具", theme=gr.themes.Soft()) as demo:
    gr.Markdown("# 🎬 YouTube 影音下載工具")
    gr.Markdown("貼上 YouTube 網址，一鍵下載高畫質影片或轉成 MP3 音樂！初次下載時會花點時間準備轉檔工具，請耐心等候。")
    
    with gr.Row():
        url_input = gr.Textbox(label="YouTube 網址", placeholder="https://www.youtube.com/watch?v=...", scale=3)
        format_radio = gr.Radio(["影片 (MP4)", "音樂 (MP3)"], label="下載格式", value="影片 (MP4)", scale=1)
        
    with gr.Row():
        download_btn = gr.Button("開始下載", variant="primary")
        
    output_msg = gr.Textbox(label="進度與系統訊息", interactive=False, lines=3)
    
    # 按鈕綁定事件
    download_btn.click(
        fn=process_download, 
        inputs=[url_input, format_radio], 
        outputs=[output_msg]
    )

if __name__ == "__main__":
    # inbrowser=True 會在啟動時自動幫您打開瀏覽器
    print("啟動伺服器中...")
    demo.launch(inbrowser=True)
