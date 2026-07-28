import os
import sys

PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../..")
)

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from streamlit_autorefresh import st_autorefresh
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Traffic Monitoring",
    layout="wide"
)

# Refresh page every 2 seconds
st_autorefresh(interval=2000, key="traffic_refresh")

st.title("🚗 Traffic Monitoring")

st.markdown("---")

try:

    df = pd.read_csv("datasets/traffic_logs/traffic_log.csv")

    latest = df.iloc[-1]

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Vehicle Count",
            latest["Vehicle Count"]
        )

    with col2:
        st.metric(
            "Traffic Density",
            latest["Density"]
        )

    with col3:
        st.metric(
            "Congestion",
            latest["Congestion"]
        )

    st.markdown("---")

    st.subheader("Live Camera")

    # Helper function to convert avi to mp4 for browser compatibility
    import os
    import subprocess

    avi_path = "outputs/processed_video/traffic_output.avi"
    mp4_path = "outputs/processed_video/traffic_output.mp4"

    if os.path.exists(avi_path):
        needs_conversion = False
        if not os.path.exists(mp4_path):
            needs_conversion = True
        elif os.path.getmtime(avi_path) > os.path.getmtime(mp4_path):
            needs_conversion = True

        if needs_conversion:
            try:
                import imageio_ffmpeg
                ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()
                subprocess.run([
                    ffmpeg_path,
                    "-y",
                    "-i", avi_path,
                    "-c:v", "libx264",
                    "-pix_fmt", "yuv420p",
                    mp4_path
                ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            except Exception as e:
                st.error(f"Error converting video format: {e}")

    if os.path.exists(mp4_path):
        with open(mp4_path, "rb") as video_file:
            video_bytes = video_file.read()
        st.video(video_bytes)
    elif os.path.exists(avi_path):
        st.warning("Processed video is in AVI format which is not supported by your browser. Run the monitor script again to auto-convert, or ensure 'imageio-ffmpeg' is installed.")
    else:
        st.warning("No processed video found.")

    st.markdown("---")

    st.subheader("Recent Traffic Logs")

    st.dataframe(
        df,
        use_container_width=True
    )

except FileNotFoundError:

    st.warning("No traffic data available.")