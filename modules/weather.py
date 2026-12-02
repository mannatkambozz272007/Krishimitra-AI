"""modules/weather.py - Weather analysis, OpenWeatherMap API integration, and agro-meteorological advisories.
"""
import os
import requests
import streamlit as st
from typing import Dict, Any, Optional
from config import WEATHER_API_KEY, WEATHER_API_BASE_URL
from utils.translations import t

# Punjab Agricultural Benchmark Stations (Representative Agro-climatic Zones)
PUNJAB_REGIONS = {
    "Ludhiana (Central Plain Zone - PAU)": {
        "lat": 30.9010, "lon": 75.8573,
        "normal_temp": 26.5, "normal_hum": 68.0, "normal_rain": 95.0,
        "zone": "Central Plain Zone (Paddy-Wheat Hub)"
    },
    "Bathinda (South-Western Semi-Arid Zone)": {
        "lat": 30.2110, "lon": 74.9455,
        "normal_temp": 29.0, "normal_hum": 55.0, "normal_rain": 45.0,
        "zone": "South-Western Dry Zone (Cotton-Wheat-Kinnow Tract)"
    },
    "Amritsar (Western Undulating Plain)": {
        "lat": 31.6340, "lon": 74.8723,
        "normal_temp": 25.5, "normal_hum": 70.0, "normal_rain": 110.0,
        "zone": "Western Zone (Basmati Rice Speciality)"
    },
    "Jalandhar (Doaba Sub-Humid Tract)": {
        "lat": 31.3260, "lon": 75.5762,
        "normal_temp": 26.0, "normal_hum": 66.0, "normal_rain": 90.0,
        "zone": "Doaba Zone (Potato-Vegetables-Paddy)"
    },
    "Patiala (South-Eastern Plain)": {
        "lat": 30.3398, "lon": 76.3869,
        "normal_temp": 27.0, "normal_hum": 65.0, "normal_rain": 85.0,
        "zone": "Eastern Plain Zone"
    },
    "Fazilka / Abohar (Arid South-Western Border)": {
        "lat": 30.4037, "lon": 74.0254,
        "normal_temp": 30.0, "normal_hum": 48.0, "normal_rain": 35.0,
        "zone": "Kinnow & Cotton Heartland"
    }
}

def fetch_live_weather(lat: float, lon: float, api_key: str) -> Optional[Dict[str, Any]]:
    """Fetch live weather from OpenWeatherMap API."""
    if not api_key:
        return None
    try:
        params = {
            "lat": lat,
            "lon": lon,
            "appid": api_key,
            "units": "metric"
        }
        resp = requests.get(WEATHER_API_BASE_URL, params=params, timeout=5)
        if resp.status_code == 200:
            data = resp.json()
            return {
                "source": "OpenWeatherMap Live API",
                "temp": data["main"]["temp"],
                "humidity": data["main"]["humidity"],
                "pressure": data["main"]["pressure"],
                "condition": data["weather"][0]["description"].title(),
                "rain_3h": data.get("rain", {}).get("1h", data.get("rain", {}).get("3h", 0.0)),
                "wind_speed": data["wind"]["speed"],
                "city": data.get("name", "Field Station")
            }
        else:
            return None
    except Exception:
        return None

def generate_weather_advisory(temp: float, humidity: float, rainfall: float) -> Dict[str, str]:
    """Generate agronomic advisories based on meteorological conditions."""
    irrigation_advisory = ""
    spraying_advisory = ""
    pest_warning = ""
    
    # Irrigation
    if rainfall > 20.0:
        irrigation_advisory = "Suspend immediate field irrigation. Ensure field bunds are intact to harvest rainwater. Drain waterlogged low-lying basins."
    elif rainfall > 5.0:
        irrigation_advisory = "Light rainfall observed. Postpone scheduled tube-well irrigation by 48-72 hours to conserve electricity and groundwater."
    else:
        if temp > 35.0:
            irrigation_advisory = "High heat load. Irrigate during evening hours to minimize evapotranspiration losses and prevent floral abortion."
        else:
            irrigation_advisory = "Normal irrigation schedule recommended according to crop growth stage."
            
    # Spraying window
    if rainfall > 2.0 or humidity > 85.0:
        spraying_advisory = "Unfavorable spraying conditions: High wash-off risk from precipitation and prolonged leaf moisture. Delay pesticide and foliar fertilizer sprays."
    else:
        spraying_advisory = "Favorable spraying window: Clear weather window suitable for foliar micronutrient or protective fungicide application."
        
    # Pest / Disease warning
    if humidity > 80.0 and temp >= 24.0 and temp <= 32.0:
        pest_warning = "High fungal risk: Warm and humid conditions favor sheath blight, yellow rust, downy mildew, and sucking pests. Regular scouting advised."
    elif temp > 36.0:
        pest_warning = "Heat stress warning: Monitor for whitefly population flares and mite activity on cotton and vegetable foliage."
    else:
        pest_warning = "Low immediate disease risk. Maintain regular integrated pest management (IPM) vigilance."
        
    return {
        "irrigation": irrigation_advisory,
        "spraying": spraying_advisory,
        "pest": pest_warning
    }

def render_weather_module(lang: str = "en"):
    """Render the Weather Insights UI view."""
    st.markdown(f"## {t('weather_title', lang)}")
    st.markdown(f"*{t('weather_desc', lang)}*")
    st.markdown("---")
    
    # Mode selector
    mode = st.radio(
        t("weather_mode", lang),
        [t("weather_mode_manual", lang), t("weather_mode_api", lang)],
        horizontal=True
    )
    
    selected_region_name = st.selectbox(
        t("weather_city_select", lang),
        list(PUNJAB_REGIONS.keys())
    )
    region_info = PUNJAB_REGIONS[selected_region_name]
    
    weather_data = None
    data_source_label = ""
    
    if mode == t("weather_mode_api", lang):
        api_key_input = st.text_input(
            "Enter OpenWeatherMap API Key (or set WEATHER_API_KEY in .env)",
            value=WEATHER_API_KEY,
            type="password"
        )
        if api_key_input:
            with st.spinner("Fetching live meteorological observations..."):
                weather_data = fetch_live_weather(region_info["lat"], region_info["lon"], api_key_input)
                if weather_data:
                    data_source_label = "🟢 Verified Live Weather Observation (OpenWeatherMap)"
                else:
                    st.error("Could not fetch live API data. Please verify your API key or network connection.")
        else:
            st.info("Please enter a valid OpenWeatherMap API key to fetch real-time station data.")
            
    # Fallback or manual mode
    if not weather_data:
        data_source_label = "🟡 Regional Station Agro-Climatic Normal (Manual / Preset Data)"
        col1, col2, col3 = st.columns(3)
        with col1:
            temp = st.number_input(f"{t('weather_temp', lang)} (°C)", value=float(region_info["normal_temp"]), step=0.5)
        with col2:
            hum = st.number_input(f"{t('weather_humidity', lang)} (%)", value=float(region_info["normal_hum"]), step=1.0)
        with col3:
            rain = st.number_input(f"{t('weather_rain', lang)} (mm)", value=float(region_info["normal_rain"]), step=1.0)
            
        weather_data = {
            "source": "Manual / Regional Presets",
            "temp": temp,
            "humidity": hum,
            "rain_3h": rain,
            "condition": "Seasonal Normal",
            "wind_speed": 4.5
        }
        
    st.markdown(f"**Data Status:** `{data_source_label}`")
    st.markdown(f"**Agro-Climatic Zone:** *{region_info['zone']}*")
    
    # Display Current Weather Metrics
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.markdown(f"""
        <div class="km-stat-card">
            <span class="km-stat-label">{t('weather_temp', lang)}</span>
            <span class="km-stat-value">{weather_data['temp']} <font size="3">°C</font></span>
            <span class="km-stat-desc">Condition: {weather_data['condition']}</span>
        </div>
        """, unsafe_allow_html=True)
    with m2:
        st.markdown(f"""
        <div class="km-stat-card">
            <span class="km-stat-label">{t('weather_humidity', lang)}</span>
            <span class="km-stat-value">{weather_data['humidity']} <font size="3">%</font></span>
            <span class="km-stat-desc">Relative humidity</span>
        </div>
        """, unsafe_allow_html=True)
    with m3:
        st.markdown(f"""
        <div class="km-stat-card">
            <span class="km-stat-label">{t('weather_rain', lang)}</span>
            <span class="km-stat-value">{weather_data['rain_3h']} <font size="3">mm</font></span>
            <span class="km-stat-desc">Precipitation index</span>
        </div>
        """, unsafe_allow_html=True)
    with m4:
        st.markdown(f"""
        <div class="km-stat-card">
            <span class="km-stat-label">Wind Speed</span>
            <span class="km-stat-value">{weather_data.get('wind_speed', 3.5)} <font size="3">m/s</font></span>
            <span class="km-stat-desc">Atmospheric flow</span>
        </div>
        """, unsafe_allow_html=True)
        
    st.markdown("<br/>", unsafe_allow_html=True)
    
    # Advisories
    st.markdown(f"### {t('weather_advisory', lang)}")
    advisories = generate_weather_advisory(weather_data["temp"], weather_data["humidity"], weather_data["rain_3h"])
    
    c_adv1, c_adv2, c_adv3 = st.columns(3)
    with c_adv1:
        st.markdown(f"""
        <div class="km-card">
            <h4 style="color:#174C35; margin-top:0;">💧 Irrigation Advisory</h4>
            <p style="font-size:0.9rem;">{advisories['irrigation']}</p>
        </div>
        """, unsafe_allow_html=True)
    with c_adv2:
        st.markdown(f"""
        <div class="km-card">
            <h4 style="color:#174C35; margin-top:0;">🚜 Spraying Window</h4>
            <p style="font-size:0.9rem;">{advisories['spraying']}</p>
        </div>
        """, unsafe_allow_html=True)
    with c_adv3:
        st.markdown(f"""
        <div class="km-card">
            <h4 style="color:#174C35; margin-top:0;">🐛 Pest & Disease Risk</h4>
            <p style="font-size:0.9rem;">{advisories['pest']}</p>
        </div>
        """, unsafe_allow_html=True)
