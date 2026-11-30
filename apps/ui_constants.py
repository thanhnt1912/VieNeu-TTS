import gradio as gr

# Clean Minimal Theme — Blue/Slate palette, crisp borders, zero heavy shadows,
# automatic Light/Dark mode adaptation following browser preferences.
theme = gr.themes.Base(
    primary_hue=gr.themes.colors.blue,
    secondary_hue=gr.themes.colors.slate,
    neutral_hue=gr.themes.colors.slate,
    radius_size=gr.themes.sizes.radius_md,
    spacing_size=gr.themes.sizes.spacing_md,
    text_size=gr.themes.sizes.text_md,
    font=[gr.themes.GoogleFont("Inter"), "ui-sans-serif", "system-ui", "-apple-system", "sans-serif"],
    font_mono=[gr.themes.GoogleFont("JetBrains Mono"), "ui-monospace", "SFMono-Regular", "monospace"],
).set(
    # Surface & Canvas — Light / Dark
    body_background_fill="#f8fafc",
    body_background_fill_dark="#090d16",
    background_fill_primary="#ffffff",
    background_fill_primary_dark="#0f172a",
    background_fill_secondary="#f1f5f9",
    background_fill_secondary_dark="#1e293b",
    block_background_fill="#ffffff",
    block_background_fill_dark="#0f172a",
    # Crisp 1px borders, no heavy shadows
    border_color_primary="#e2e8f0",
    border_color_primary_dark="#1e293b",
    block_border_width="1px",
    block_shadow="none",
    block_shadow_dark="none",
    input_shadow="none",
    input_shadow_dark="none",
    input_background_fill="#ffffff",
    input_background_fill_dark="#0b1120",
    input_border_color="#cbd5e1",
    input_border_color_dark="#334155",
    input_border_color_focus="#2563eb",
    input_border_color_focus_dark="#3b82f6",
    # Typography contrast (WCAG AA)
    body_text_color="#0f172a",
    body_text_color_dark="#f1f5f9",
    body_text_color_subdued="#475569",
    body_text_color_subdued_dark="#94a3b8",
    block_label_text_color="#334155",
    block_label_text_color_dark="#cbd5e1",
    block_title_text_color="#0f172a",
    block_title_text_color_dark="#f8fafc",
    # Primary Buttons — solid studio blue (no gradients)
    button_primary_background_fill="#2563eb",
    button_primary_background_fill_hover="#1d4ed8",
    button_primary_background_fill_dark="#2563eb",
    button_primary_background_fill_hover_dark="#3b82f6",
    button_primary_text_color="#ffffff",
    button_primary_text_color_dark="#ffffff",
    button_primary_border_color="#2563eb",
    button_primary_border_color_dark="#2563eb",
    button_large_radius="8px",
    button_small_radius="6px",
    shadow_drop="none",
    shadow_drop_lg="none",
    button_primary_shadow="none",
    button_primary_shadow_hover="none",
    button_primary_shadow_active="none",
    button_primary_shadow_dark="none",
    button_secondary_shadow="none",
    button_secondary_shadow_dark="none",
)

css = """
/* Full-Width Fluid Responsive Layout (Gradio 5 main.app.fillable) */
.gradio-container {
    width: 100% !important;
    max-width: 100% !important;
    margin: 0 !important;
    padding: 0 !important;
    box-sizing: border-box !important;
}
main.app,
.gradio-container .fillable,
.gradio-container .contain {
    width: 100% !important;
    max-width: 100% !important;
    margin: 0 !important;
    box-sizing: border-box !important;
}
main.app {
    padding: 14px clamp(12px, 1.8vw, 28px) 24px !important;
}
.studio-shell {
    width: 100% !important;
    max-width: 100% !important;
    gap: 14px !important;
}

/* Hide default Gradio footer clutter */
footer {
    display: none !important;
}

/* Top Brand Header — Clean Minimal */
.ntt-topbar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 12px;
    padding: 14px 18px;
    background: var(--block-background-fill);
    border: 1px solid var(--border-color-primary);
    border-radius: 10px;
}
.ntt-brand {
    display: flex;
    align-items: center;
    gap: 12px;
}
.ntt-logo {
    width: 36px;
    height: 36px;
    border-radius: 8px;
    background: #2563eb;
    color: #ffffff;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}
.ntt-brand-text {
    display: flex;
    flex-direction: column;
    gap: 2px;
}
.ntt-title-row {
    display: flex;
    align-items: center;
    gap: 8px;
}
.ntt-title {
    margin: 0 !important;
    font-size: 1.15rem !important;
    font-weight: 700 !important;
    letter-spacing: -0.02em;
    line-height: 1.25 !important;
    color: var(--body-text-color) !important;
}
.ntt-badge {
    font-size: 0.72rem;
    font-weight: 600;
    padding: 2px 8px;
    border-radius: 999px;
    background: rgba(37, 99, 235, 0.1);
    color: #2563eb;
    border: 1px solid rgba(37, 99, 235, 0.22);
    letter-spacing: 0.01em;
}
.dark .ntt-badge {
    background: rgba(59, 130, 246, 0.16);
    color: #60a5fa;
    border-color: rgba(59, 130, 246, 0.3);
}
.ntt-subtitle {
    margin: 0 !important;
    font-size: 0.82rem;
    color: var(--body-text-color-subdued);
}

/* Compact Engine Bar */
.engine-card {
    background: var(--block-background-fill);
    border: 1px solid var(--border-color-primary);
    border-radius: 10px;
    padding: 12px 16px !important;
}
.engine-row {
    align-items: flex-end !important;
    gap: 12px !important;
}
.engine-load-btn {
    min-height: 42px !important;
}
.engine-status-bar {
    margin-top: 6px !important;
    padding: 6px 10px !important;
    border-radius: 6px;
    background: var(--background-fill-secondary);
    border: 1px solid var(--border-color-primary);
}
.engine-status-bar p {
    margin: 0 !important;
    font-size: 0.84rem !important;
    line-height: 1.45 !important;
    color: var(--body-text-color-subdued) !important;
}
.engine-status-bar code {
    font-size: 0.8rem !important;
    padding: 1px 5px !important;
    border-radius: 4px !important;
}

/* Workspace Grid — Full-width fluid columns + Mobile/Tablet breakpoints */
.workspace-row {
    width: 100% !important;
    align-items: flex-start !important;
    gap: clamp(14px, 1.6vw, 24px) !important;
}
.input-panel, .output-panel {
    gap: 12px !important;
    min-width: 0;
}
@media (min-width: 1024px) {
    .output-panel {
        position: sticky;
        top: 16px;
    }
}
@media (max-width: 1023px) {
    main.app {
        padding: 10px 12px 20px !important;
    }
    .workspace-row {
        flex-direction: column !important;
    }
    .input-panel, .output-panel {
        width: 100% !important;
        min-width: 100% !important;
        flex: 1 1 100% !important;
    }
}
@media (max-width: 640px) {
    main.app {
        padding: 8px 8px 16px !important;
    }
    .ntt-topbar {
        padding: 12px 14px;
    }
    .engine-card {
        padding: 10px 12px !important;
    }
    .engine-row, .action-row {
        flex-direction: column !important;
        align-items: stretch !important;
    }
    .engine-load-btn {
        width: 100% !important;
    }
}

/* Tabs refinement */
.tabs > .tab-nav {
    border-bottom: 1px solid var(--border-color-primary) !important;
    gap: 4px !important;
}
.tabs > .tab-nav > button {
    font-weight: 500 !important;
    font-size: 0.9rem !important;
    padding: 8px 14px !important;
    border-radius: 6px 6px 0 0 !important;
}
.tabs > .tab-nav > button.selected {
    color: #2563eb !important;
    font-weight: 600 !important;
}
.dark .tabs > .tab-nav > button.selected {
    color: #60a5fa !important;
}

/* Textareas & Script Editor */
.prose-editor textarea, .script-box textarea {
    font-family: 'Inter', ui-sans-serif, system-ui, sans-serif !important;
    font-size: 0.95rem !important;
    line-height: 1.65 !important;
}

/* Output Card & Telemetry */
.output-card {
    background: var(--block-background-fill);
    border: 1px solid var(--border-color-primary);
    border-radius: 10px;
    padding: 14px !important;
}
.output-header {
    margin: 0 0 4px 0 !important;
}
.output-header p {
    margin: 0 !important;
    font-size: 0.92rem !important;
    font-weight: 600 !important;
    color: var(--body-text-color) !important;
}
.status-box textarea, .estimate-box textarea {
    font-family: 'JetBrains Mono', ui-monospace, monospace !important;
    font-size: 0.82rem !important;
    line-height: 1.5 !important;
    text-align: left !important;
}

/* Compact Inline Controls */
.field-caption { margin: 4px 0 -6px 0; }
.field-caption p { margin: 0; font-size: 0.84rem; color: var(--block-label-text-color); font-weight: 500; }
.inline-row { align-items: center !important; gap: 8px !important; }
.action-row { align-items: center !important; gap: 10px !important; }

/* Minimal Footer */
.ntt-footer {
    text-align: center;
    padding-top: 8px;
    font-size: 0.78rem;
    color: var(--body-text-color-subdued);
}
"""

head_html = """
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%232563eb'/%3E%3Cpath d='M8 16v0M12 11v10M16 7v18M20 12v8M24 15v2' stroke='%23ffffff' stroke-width='2.6' stroke-linecap='round'/%3E%3C/svg%3E">
<meta http-equiv="Content-Security-Policy" content="upgrade-insecure-requests">
<meta name="color-scheme" content="light dark">
"""

DEFAULT_TEXT_GPU = "Hà Nội, trái tim của Việt Nam, là một thành phố ngàn năm văn hiến với bề dày lịch sử và văn hóa độc đáo. Bước chân trên những con phố cổ kính quanh Hồ Hoàn Kiếm, du khách như được du hành ngược thời gian, chiêm ngưỡng kiến trúc Pháp cổ điển hòa quyện với nét kiến trúc truyền thống Việt Nam. Mỗi con phố trong khu phố cổ mang một tên gọi đặc trưng, phản ánh nghề thủ công truyền thống từng thịnh hành nơi đây như phố Hàng Bạc, Hàng Đào, Hàng Mã. Ẩm thực Hà Nội cũng là một điểm nhấn đặc biệt, từ tô phở nóng hổi buổi sáng, bún chả thơm lừng trưa hè, đến chè Thái ngọt ngào chiều thu. Những món ăn dân dã này đã trở thành biểu tượng của văn hóa ẩm thực Việt, được cả thế giới yêu mến. Người Hà Nội nổi tiếng với tính cách hiền hòa, lịch thiệp nhưng cũng rất cầu toàn trong từng chi tiết nhỏ, từ cách pha trà sen cho đến cách chọn hoa sen tây để thưởng trà."
DEFAULT_TEXT_TURBO = (
    "Trước đây, hệ thống điện chủ yếu sử dụng direct current, nhưng Tesla đã chứng minh rằng alternating current is more efficient for long-distance transmission. Nhờ đó, điện có thể được truyền đi xa hơn với ít tổn thất năng lượng hơn. Đây là một bước tiến cực kỳ quan trọng trong ngành điện.\n\n"
    "Một trong những phát minh nổi tiếng của ông là Tesla coil, một thiết bị có thể tạo ra điện áp rất cao và những tia sét nhân tạo. This device is still used today in demonstrations và trong một số ứng dụng nghiên cứu. Khi nhìn thấy những tia điện này, nhiều người cảm thấy vừa ấn tượng vừa hơi đáng sợ."
)

# v3 Turbo demo text — khoe giọng tự nhiên + tag cảm xúc [cười] (tính năng mới, thử nghiệm).
DEFAULT_TEXT_V3 = (
    "Xin chào mọi người! [hắng giọng] Như bạn đang nghe thấy đấy, tốc độ xử lý của mình cực kỳ nhanh và mượt mà, giúp phản hồi gần như ngay lập tức theo thời gian thực. Chính vì vậy, mình rất phù hợp để ứng dụng trực tiếp vào các hệ thống Chatbot thông minh, trợ lý ảo, hoặc làm tổng đài viên tự động cho các doanh nghiệp. Tiện lợi quá đúng không ạ? [cười] Hi vọng phiên bản nâng cấp v3 này sẽ mang lại trải nghiệm tuyệt vời cho dự án của bạn."
)
