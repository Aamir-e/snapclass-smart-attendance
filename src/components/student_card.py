import streamlit as st

def subject_card(name, code, section, stats=None, footer_callback=None):
    stats_html = ""
    if stats:
        pills = "".join(
            f'<div style="background:#EB459E18; color:#1e293b; padding:5px 12px; '
            f'border-radius:12px; font-size:0.9rem;">{icon} <b>{value}</b> {label}</div>'
            for icon, label, value in stats
        )
        stats_html = (
            f'<div style="display:flex; gap:8px; flex-wrap:wrap; margin-top:12px;">'
            f"{pills}</div>"
        )

    html = (
        f'<div style="background:white; border:1px solid #000000; '
        f'border-left:8px solid #EB459E; padding:25px; border-radius:20px; '
        f'margin-bottom:16px;">'
        f'<p style="margin:0; color:black; font-size:1.5rem;">{name}</p>'
        f'<p style="color:#64748b; margin:10px 0 0 0;">Code : '
        f'<span style="background:#E0E3FF; color:#5865F2; padding:2px 8px; '
        f'border-radius:5px;">{code}</span> | Section : {section}</p>'
        f"{stats_html}"
        f"</div>"
    )

    st.markdown(html, unsafe_allow_html=True)

    if footer_callback:
        footer_callback()