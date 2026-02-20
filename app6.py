import streamlit as st
import fitz  # PyMuPDF
import io

def crop_label_fullpage(input_pdf_bytes, crop_height, left_margin, right_margin, top_margin):
    doc = fitz.open(stream=input_pdf_bytes, filetype="pdf")
    out_pdf = fitz.open()

    # 4x6 inches in points (72 DPI PDF space)
    LABEL_W = 4 * 72   # 288
    LABEL_H = 6 * 72   # 432

    for page in doc:
        # Crop ONLY the actual label area (excluding margins)
        crop_rect = fitz.Rect(
            left_margin,
            top_margin,
            page.rect.width - right_margin,
            crop_height + top_margin
        )

        # Create exact 4x6 page
        new_page = out_pdf.new_page(
            width=LABEL_W,
            height=LABEL_H
        )

        # FULL PAGE target (no margins, no centering)
        target_rect = fitz.Rect(
            0,
            0,
            LABEL_W,
            LABEL_H
        )

        # 🔥 SCALE cropped label to FULL 4x6 page (no proportion - stretch to fit)
        new_page.show_pdf_page(
            target_rect,
            doc,
            page.number,
            clip=crop_rect,
            keep_proportion=False
        )

    output = io.BytesIO()
    out_pdf.save(output)
    out_pdf.close()
    doc.close()

    return output.getvalue()


# ---------------- STREAMLIT UI ----------------

st.set_page_config(
    page_title="Thermal Label Pro",
    page_icon="🏷️",
    layout="centered"
)

st.title("🏷️ Thermal Label Formatter (4×6 Full Page)")
st.caption("Exact crop • Full-page scale • Warehouse-grade output")

uploaded_file = st.file_uploader(
    "Upload Flipkart A4 Invoice PDF",
    type="pdf"
)

st.sidebar.header("Fine-tuning")
crop_val = st.sidebar.slider(
    "Crop height (points)",
    min_value=300,
    max_value=450,
    value=365,
    help="Adjust only if Flipkart changes layout"
)

left_margin = st.sidebar.slider(
    "Left margin to crop (points)",
    min_value=0,
    max_value=200,
    value=171,
    help="Remove left whitespace from A4 page"
)

right_margin = st.sidebar.slider(
    "Right margin to crop (points)",
    min_value=0,
    max_value=200,
    value=170,
    help="Remove right whitespace from A4 page"
)

top_margin = st.sidebar.slider(
    "Top margin to crop (points)",
    min_value=0,
    max_value=100,
    value=18,
    help="Shift content upward by cropping from top"
)

if uploaded_file:
    if st.button("🚀 Generate FULL-PAGE 4×6 Label"):
        with st.spinner("Generating professional thermal label…"):
            try:
                final_pdf = crop_label_fullpage(
                    uploaded_file.read(),
                    crop_val,
                    left_margin,
                    right_margin,
                    top_margin
                )

                st.success("✅ 4×6 label generated (full page, no scaling issues)")

                st.download_button(
                    label="⬇️ Download 4×6 Thermal Label PDF",
                    data=final_pdf,
                    file_name="Flipkart_4x6_FULLPAGE_Label.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )

            except Exception as e:
                st.error(f"Error: {e}")

st.info(
    "💡 Print settings: Paper = 4×6 | Scale = 100% | Disable Fit-to-Page"
)
