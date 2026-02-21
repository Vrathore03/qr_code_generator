import streamlit as st
import qrcode
from qrcode.constants import ERROR_CORRECT_L, ERROR_CORRECT_M, ERROR_CORRECT_Q, ERROR_CORRECT_H
from PIL import Image
import base64
from io import BytesIO

# Page configuration
st.set_page_config(
    page_title="QR Code Generator Pro",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern design
st.markdown("""
<style>
    /* Main container styling */
    /* ===============================
   FULL BACKGROUND IMAGE
=================================*/

.stApp {
    background: 
        linear-gradient(rgba(0, 0, 0, 0.80), rgba(0, 0, 0, 0.80)),
        url("https://images.unsplash.com/photo-1599658880436-c61792e70672?q=80&w=2070&auto=format&fit=crop") 
        no-repeat center center fixed;
    
    background-size: cover;
}


/* Remove white default background */
.block-container {
    padding-top: 1rem;
    background: transparent !important;
}


/* ===============================
   HEADER STYLING
=================================*/

.main-header {
    font-size: 3.5rem;
    font-weight: 800;
    background: linear-gradient(120deg, #00f5d4 0%, #00bbf9 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    text-align: center;
    margin-bottom: 0.5rem;
}

.sub-header {
    font-size: 1.2rem;
    color: #e2e8f0;
    text-align: center;
    margin-bottom: 2rem;
}


/* ===============================
   GLASS CARD DESIGN
=================================*/

.card {
    background: rgba(0, 0, 0, 0.65);
    backdrop-filter: blur(12px);
    padding: 2rem;
    border-radius: 20px;
    box-shadow: 0 8px 30px rgba(0,0,0,0.6);
    border: 1px solid rgba(255,255,255,0.1);
    margin-bottom: 1.5rem;
    color: white;
}


/* ===============================
   QR PREVIEW CONTAINER
=================================*/

.qr-container {
    background: rgba(0, 0, 0, 0.65);
    padding: 3rem;
    border-radius: 20px;
    text-align: center;
    backdrop-filter: blur(10px);
    box-shadow: inset 0 4px 15px rgba(0,0,0,0.5);
}


/* ===============================
   SECTION HEADER
=================================*/

.section-header {
    color: #00f5d4;
    font-size: 1.5rem;
    font-weight: 700;
    margin-bottom: 1.5rem;
    border-bottom: 2px solid rgba(255,255,255,0.1);
    padding-bottom: 0.5rem;
}


/* ===============================
   BUTTON STYLING
=================================*/

.stDownloadButton > button {
    background: linear-gradient(135deg, #00f5d4 0%, #00bbf9 100%);
    color: #0f172a;
    border: none;
    padding: 0.75rem 2rem;
    font-size: 1.1rem;
    font-weight: 600;
    border-radius: 50px;
    box-shadow: 0 6px 20px rgba(0,245,212,0.5);
    transition: all 0.3s ease;
    width: 100%;
}

.stDownloadButton > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 10px 30px rgba(0,245,212,0.7);
}


/* ===============================
   SIDEBAR STYLING
=================================*/

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #141e30 0%, #243b55 100%);
}

[data-testid="stSidebar"] * {
    color: #e2e8f0 !important;
}


/* ===============================
   LABEL TEXT FIX
=================================*/

div[data-testid="stWidgetLabel"] > label {
    color: #ffffff !important;
    font-weight: 600 !important;
    font-size: 14px !important;
}


/* ===============================
   PLACEHOLDER COLOR
=================================*/

input::placeholder,
textarea::placeholder {
    color: #bbbbbb !important;
    opacity: 1 !important;
}


/* ===============================
   REMOVE WHITE CONTAINERS
=================================*/

.element-container {
    background-color: transparent !important;
}


/* ===============================
   SCROLLBAR
=================================*/

::-webkit-scrollbar {
    width: 8px;
}

::-webkit-scrollbar-track {
    background: rgba(255,255,255,0.05);
}

::-webkit-scrollbar-thumb {
    background: #00bbf9;
    border-radius: 4px;
}
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# Error correction mapping
ERROR_CORRECTION_MAP = {
    "L (7% recovery)": ERROR_CORRECT_L,
    "M (15% recovery)": ERROR_CORRECT_M,
    "Q (25% recovery)": ERROR_CORRECT_Q,
    "H (30% recovery)": ERROR_CORRECT_H,
}

# Initialize session state
if 'history' not in st.session_state:
    st.session_state.history = []

def optimize_image_for_qr(image, max_size_kb=50):
    """Optimize image to reduce file size for QR encoding."""
    # Convert to RGB if necessary (removes transparency)
    if image.mode in ('RGBA', 'LA', 'P'):
        background = Image.new('RGB', image.size, (255, 255, 255))
        if image.mode == 'P':
            image = image.convert('RGBA')
        background.paste(image, mask=image.split()[-1] if image.mode == 'RGBA' else None)
        image = background
    
    # Start with original quality
    quality = 85
    buffer = BytesIO()
    
    # Determine format
    if image.format == 'PNG':
        image.save(buffer, format='PNG', optimize=True)
    else:
        image.save(buffer, format='JPEG', quality=quality, optimize=True)
    
    file_size = buffer.tell() / 1024  # Size in KB
    
    # If still too large, resize the image
    if file_size > max_size_kb:
        # Calculate new dimensions (reduce by 50%)
        new_width = int(image.width * 0.5)
        new_height = int(image.height * 0.5)
        image = image.resize((new_width, new_height), Image.Resampling.LANCZOS)
        
        # Save again with lower quality if JPEG
        buffer = BytesIO()
        if image.format == 'PNG':
            image.save(buffer, format='PNG', optimize=True)
        else:
            image.save(buffer, format='JPEG', quality=70, optimize=True)
    
    return image, buffer

def image_to_data_uri(uploaded_file, max_size_kb=50):
    """Convert uploaded image to optimized data URI for QR encoding."""
    if uploaded_file is not None:
        try:
            # Read and optimize the image
            image = Image.open(uploaded_file)
            optimized_image, buffer = optimize_image_for_qr(image, max_size_kb)
            
            # Determine MIME type
            mime_type = "image/jpeg" if optimized_image.format == 'JPEG' else "image/png"
            
            # Encode to base64
            b64 = base64.b64encode(buffer.getvalue()).decode('utf-8')
            
            # Create data URI
            data_uri = f"data:{mime_type};base64,{b64}"
            
            return data_uri, len(data_uri), len(b64)  # Return data_uri and lengths for info
            
        except Exception as e:
            st.error(f"Error processing image: {str(e)}")
            return None, 0, 0
    
    return None, 0, 0

def generate_qr(data, error_correction, box_size, border, fill_color, back_color, logo_img=None):
    """Generate QR code with optional logo."""
    if logo_img:
        error_correction = ERROR_CORRECT_H

    qr = qrcode.QRCode(
        version=None,  # Let the library choose the appropriate version
        error_correction=error_correction,
        box_size=box_size,
        border=border,
    )
    
    try:
        qr.add_data(data)
        qr.make(fit=True)
        
        # Check if data is too large
        if hasattr(qr, 'version') and qr.version > 40:
            st.error("❌ Data too large for QR code. Maximum capacity exceeded.")
            st.info("💡 For image QR codes, try using a smaller image file (< 50KB)")
            return None
            
        img = qr.make_image(fill_color=fill_color, back_color=back_color).convert("RGB")

        if logo_img:
            if logo_img.mode != 'RGBA':
                logo_img = logo_img.convert('RGBA')
            logo_size = int(min(img.size) / 6)
            logo_img = logo_img.resize((logo_size, logo_size), Image.Resampling.LANCZOS)
            pos = ((img.size[0] - logo_size) // 2, (img.size[1] - logo_size) // 2)
            img.paste(logo_img, pos, logo_img)
        
        return img
        
    except qrcode.exceptions.DataOverflowError:
        st.error("❌ Data too large for QR code. Maximum capacity exceeded.")
        st.info("💡 For image QR codes, try using a smaller image file (< 50KB)")
        return None
    except Exception as e:
        st.error(f"❌ Error generating QR code: {str(e)}")
        return None

def wifi_format(ssid, password, encryption, hidden=False):
    """Format WiFi credentials for QR code."""
    hidden_flag = "H:true" if hidden else "H:false"
    return f"WIFI:T:{encryption};S:{ssid};P:{password};{hidden_flag};;"

def vcard_format(name, org, title, phone, email, website, address=""):
    """Format vCard data."""
    vcard = (
        "BEGIN:VCARD\n"
        "VERSION:3.0\n"
        f"FN:{name}\n"
        f"ORG:{org}\n"
        f"TITLE:{title}\n"
        f"TEL:{phone}\n"
        f"EMAIL:{email}\n"
        f"URL:{website}\n"
        f"ADR:{address}\n"
        "END:VCARD"
    )
    return vcard

def sms_format(phone, message):
    """Format SMS data for QR code."""
    return f"SMSTO:{phone}:{message}"

def event_format(title, location, start, end, description):
    """Format calendar event for QR code."""
    event = (
        "BEGIN:VEVENT\n"
        f"SUMMARY:{title}\n"
        f"LOCATION:{location}\n"
        f"DTSTART:{start}\n"
        f"DTEND:{end}\n"
        f"DESCRIPTION:{description}\n"
        "END:VEVENT"
    )
    return event

def main():
    # Header
    st.markdown('<h1 class="main-header">QR Code Generator Pro</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Create professional QR codes with advanced customization • Fast • Secure • Easy</p>', unsafe_allow_html=True)

    # Sidebar
    with st.sidebar:
        st.markdown("### 🎨 Quick Settings")
        
        # Theme presets
        st.markdown("#### Color Themes")
        theme = st.selectbox(
            "Choose a preset",
            ["Custom", "Classic Black & White", "Neon Cyan", "Electric Purple", 
             "Sunset Vibes", "Mint Fresh", "Coral Dream", "Deep Ocean", 
             "Golden Hour", "Cherry Blossom", "Matrix Green", "Lavender Sky",
             "Midnight Blue", "Tangerine Pop"],
            key="theme_selector"
        )
        
        theme_colors = {
            "Classic Black & White": ("#000000", "#ffffff"),
            "Neon Cyan": ("#06b6d4", "#0a0a0a"),
            "Electric Purple": ("#a855f7", "#1a1a2e"),
            "Sunset Vibes": ("#f97316", "#fff7ed"),
            "Mint Fresh": ("#10b981", "#ecfdf5"),
            "Coral Dream": ("#fb7185", "#fff1f2"),
            "Deep Ocean": ("#0c4a6e", "#e0f2fe"),
            "Golden Hour": ("#f59e0b", "#fffbeb"),
            "Cherry Blossom": ("#ec4899", "#fdf2f8"),
            "Matrix Green": ("#22c55e", "#0a0a0a"),
            "Lavender Sky": ("#8b5cf6", "#f5f3ff"),
            "Midnight Blue": ("#1e40af", "#dbeafe"),
            "Tangerine Pop": ("#ea580c", "#ffedd5")
        }
        
        if theme != "Custom":
            fill_color, back_color = theme_colors[theme]
        else:
            fill_color = st.color_picker("QR Color", "#000000", key="fill_color")
            back_color = st.color_picker("Background", "#ffffff", key="back_color")
                        
        # Tips
        with st.expander("💡 Pro Tips"):
            st.markdown("""
            - Use **High (H)** error correction with logos or large data (like images)
            - For image QR codes, use small files (< 50KB) for easier scanning
            - Test QR codes before printing
            - Large images will be automatically optimized for QR encoding
            """)

    # Main content area
    col1, col2 = st.columns([1.2, 1], gap="large")

    with col1:
        st.markdown('<div class="section-header">📝 Input Configuration</div>', unsafe_allow_html=True)
        
        input_type = st.selectbox(
            "Select QR Code Type",
            ["🔤 Text", "🔗 URL", "📶 WiFi", "📧 Email", "📞 Phone",
             "👤 vCard (Business Card)", "💬 SMS"],
            help="Choose what type of data to encode"
        )

        data = ""
        data_length = 0

        if "Text" in input_type:
            data = st.text_area(
                "Enter your text",
                placeholder="Type or paste any text here...",
                height=150,
                help="Any text up to 2953 characters (depends on error correction)"
            )
            if data:
                data_length = len(data)
                st.info(f"📊 Character count: {data_length}")
                
        elif input_type == "🔗 URL":
            data = st.text_input(
                "Enter URL",
                placeholder="https://www.example.com",
                help="Must start with http:// or https://"
            )
            if data and not data.startswith(('http://', 'https://')):
                st.warning("⚠️ URL should start with http:// or https://")
            data_length = len(data)
                
        elif "WiFi" in input_type:
            st.markdown("##### WiFi Network Details")
            col_a, col_b = st.columns(2)
            with col_a:
                ssid = st.text_input("Network Name (SSID)", placeholder="MyWiFiNetwork")
                password = st.text_input("Password", type="password", placeholder="Enter password")
            with col_b:
                encryption = st.selectbox("Security Type", ["WPA", "WPA2", "WEP", "nopass"])
                hidden = st.checkbox("Hidden Network", help="Check if network is hidden")
            if ssid:
                data = wifi_format(ssid, password, encryption, hidden)
                data_length = len(data)
                st.info("📱 Scan to connect automatically")
                
        elif "Email" in input_type:
            email = st.text_input("Email Address", placeholder="user@example.com")
            subject = st.text_input("Subject (Optional)", placeholder="Email subject")
            body = st.text_area("Message (Optional)", placeholder="Email body", height=100)
            if email:
                data = f"mailto:{email}"
                if subject:
                    data += f"?subject={subject}"
                if body:
                    data += f"&body={body}"
                data_length = len(data)
                    
        elif "Phone" in input_type:
            phone = st.text_input("Phone Number", placeholder="+1234567890", help="Include country code")
            if phone:
                data = f"tel:{phone}"
                data_length = len(data)
                st.info("📞 Tap to call instantly")
                
        elif "vCard" in input_type:
            st.markdown("##### Business Card Information")
            vcol1, vcol2 = st.columns(2)
            with vcol1:
                name = st.text_input("Full Name*", placeholder="John Doe")
                org = st.text_input("Organization", placeholder="Company Inc.")
                title = st.text_input("Job Title", placeholder="Senior Manager")
                phone = st.text_input("Phone", placeholder="+1234567890")
            with vcol2:
                email = st.text_input("Email", placeholder="john@company.com")
                website = st.text_input("Website", placeholder="https://company.com")
                address = st.text_input("Address", placeholder="123 Main St, City, Country")
            if name:
                data = vcard_format(name, org, title, phone, email, website, address)
                data_length = len(data)
                st.info("👤 Save contact instantly")
                
        elif "SMS" in input_type:
            phone = st.text_input("Recipient Phone", placeholder="+1234567890")
            message = st.text_area("Message", placeholder="Your pre-filled message", height=100)
            if phone:
                data = sms_format(phone, message)
                data_length = len(data)
                st.info("💬 Send SMS quickly")
                
        # Advanced settings
        with st.expander("⚙️ Advanced Settings", expanded=False):
            adv_col1, adv_col2 = st.columns(2)
            with adv_col1:
                error_correction = st.selectbox(
                    "Error Correction",
                    list(ERROR_CORRECTION_MAP.keys()),
                    index=1,
                    help="Higher = more damage resistance but larger QR"
                )
                box_size = st.slider("Module Size", 5, 20, 10, help="Size of each square")
            with adv_col2:
                border = st.slider("Border Width", 1, 10, 4, help="Quiet zone around QR")
                logo_file = st.file_uploader(
                    "Logo Image (PNG)",
                    type=["png"],
                    help="Adds logo to center (forces high error correction)"
                )

    with col2:
        st.markdown('<div class="section-header">🎯 QR Code Preview</div>', unsafe_allow_html=True)
        
        if data and data_length > 0:
            logo_img = None
            if logo_file:
                logo_img = Image.open(logo_file)
                
            try:
                with st.spinner("🎨 Generating QR Code..."):
                    img = generate_qr(
                        data,
                        ERROR_CORRECTION_MAP[error_correction],
                        box_size,
                        border,
                        fill_color,
                        back_color,
                        logo_img
                    )
                
                if img is not None:
                    # st.markdown('<div class="qr-container">', unsafe_allow_html=True) 
                    st.image(img, use_container_width=True)
                    st.markdown('</div>', unsafe_allow_html=True)
                    
                    # Save to buffer
                    buf = BytesIO()
                    img.save(buf, format="PNG")
                    byte_im = buf.getvalue()
                    
                    # Download button
                    st.download_button(
                        label="📥 Download QR Code",
                        data=byte_im,
                        file_name=f"qr_code_{input_type.replace(' ', '_').lower()}.png",
                        mime="image/png",
                        use_container_width=True
                    )
                    
                    # Save history
                    st.session_state.history.append({
                        'type': input_type,
                        'preview': data[:50] + '...' if len(data) > 50 else data
                    })
                    
                    # QR Info
                    st.markdown("---")
                    info_col1, info_col2 = st.columns(2)
                    with info_col1:
                        st.metric("Data Length", f"{data_length} chars")
                    with info_col2:
                        st.metric("Image Size", f"{img.size[0]}×{img.size[1]}px")
                else:
                    st.markdown('<div class="qr-container">', unsafe_allow_html=True)
                    st.markdown("### ❌ Generation Failed")
                    st.markdown("Check the error message above and try again")
                    st.markdown('</div>', unsafe_allow_html=True)
                    
            except Exception as e:
                st.error(f"❌ Error generating QR code: {str(e)}")
                st.info("💡 Try reducing data length or changing error correction level")
        else:
            # st.markdown('<div class="qr-container">', unsafe_allow_html=True)
            st.markdown("### 👈 Enter data to generate")
            st.markdown("Your QR code will appear here")
            st.markdown('</div>', unsafe_allow_html=True)
            st.info("💡 Fill in the form on the left to create your QR code")

    # Footer
    st.markdown("---")
    footer_col1, footer_col2, footer_col3 = st.columns(3)
    with footer_col1:
        st.markdown("### 📱 Supported Types")
        st.markdown("Text • URL • WiFi • Email • Phone • vCard • SMS • Events")
    with footer_col2:
        st.markdown("### ✨ Features")
        st.markdown("Custom colors • Logos • Image optimization • Multiple formats")
    with footer_col3:
        st.markdown("### 🔒 Privacy")
        st.markdown("All processing done locally • No data stored • Secure")
    
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### 👨‍💻 Developed by Vaibhav")

if __name__ == "__main__":
    main()