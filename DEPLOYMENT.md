# 🚀 Panduan Deployment ke Streamlit Cloud

## Persiapan

1. **Buat Repository GitHub**
   - Buat repository baru di GitHub (private atau public)
   - Upload semua file project:
     - `app.py`
     - `requirements.txt`
     - `README.md`
     - `.streamlit/config.toml`
     - `.gitignore`

2. **Sign Up ke Streamlit Cloud**
   - Kunjungi: https://streamlit.io/cloud
   - Sign up menggunakan GitHub account
   - Authorize Streamlit Cloud untuk access repositories

## Langkah Deployment

### 1. Connect Repository

1. Login ke Streamlit Cloud dashboard
2. Click "New app"
3. Pilih repository yang telah dibuat
4. Set configuration:
   - **Main file path:** `app.py`
   - **Python version:** 3.9 atau 3.10
   - **Branch:** `main` atau `master`

### 2. Advanced Settings (Optional)

Jika memerlukan environment variables atau secrets:

1. Click "Advanced settings"
2. Tambahkan secrets di `Secrets` section (format TOML):
```toml
# Contoh untuk future API integrations
[api]
bmkg_key = "your-api-key"
mqtt_broker = "mqtt.example.com"

[database]
connection_string = "your-db-connection"
```

### 3. Deploy

1. Click "Deploy!"
2. Tunggu proses build (biasanya 2-5 menit)
3. Aplikasi akan otomatis live di URL: `https://[your-app-name].streamlit.app`

## Monitoring & Maintenance

### Logs

- Access logs melalui Streamlit Cloud dashboard
- Monitor errors dan performance issues
- Check resource usage (RAM, CPU)

### Updates

Setiap kali push ke GitHub repository:
1. Streamlit Cloud akan otomatis detect changes
2. Re-build dan re-deploy automatically
3. Downtime minimal (biasanya <1 menit)

### Resource Limits (Free Tier)

- **RAM:** 1 GB
- **CPU:** Shared
- **Storage:** 1 GB
- **Apps:** 1 public app

Jika aplikasi sering crash karena memory limit:
1. Optimize data loading (lazy loading)
2. Reduce simultaneous plots
3. Upgrade ke paid tier untuk more resources

## Custom Domain (Optional)

Untuk custom domain:

1. Upgrade ke Team atau Enterprise plan
2. Configure CNAME record:
```
CNAME: your-domain.com -> [your-app-name].streamlit.app
```
3. Update settings di Streamlit Cloud dashboard

## Alternative: Deploy ke Platform Lain

### Heroku

```bash
# Create Procfile
echo "web: streamlit run app.py --server.port=$PORT" > Procfile

# Create runtime.txt
echo "python-3.10.0" > runtime.txt

# Deploy
heroku create your-app-name
git push heroku main
```

### Railway

1. Create new project di Railway
2. Connect GitHub repository
3. Railway auto-detects Streamlit app
4. Deploy automatically

### Google Cloud Run

```bash
# Create Dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8080
CMD ["streamlit", "run", "app.py", "--server.port=8080"]

# Build and deploy
gcloud builds submit --tag gcr.io/PROJECT-ID/dc-optimizer
gcloud run deploy --image gcr.io/PROJECT-ID/dc-optimizer --platform managed
```

### AWS (EC2 atau Elastic Beanstalk)

```bash
# On EC2 instance
sudo apt update
sudo apt install python3-pip
git clone your-repo-url
cd your-repo
pip3 install -r requirements.txt
streamlit run app.py --server.port=80
```

## Troubleshooting

### Issue: App crashes dengan "Out of Memory"

**Solusi:**
- Reduce number of simultaneous visualizations
- Implement pagination untuk large datasets
- Use `st.cache_data` untuk expensive computations
- Optimize Plotly figures (reduce data points)

### Issue: Slow loading time

**Solusi:**
- Implement lazy loading untuk modules
- Cache expensive calculations dengan `@st.cache_data`
- Optimize imports (import only what's needed)
- Reduce image/chart resolution

### Issue: Dependency conflicts

**Solusi:**
- Pin exact versions di `requirements.txt`
- Test locally dengan fresh virtual environment
- Check Streamlit compatibility matrix

## Performance Optimization

### Caching Strategy

```python
@st.cache_data(ttl=3600)  # Cache for 1 hour
def expensive_calculation(param):
    # Your calculation here
    return result
```

### Memory Management

```python
# Clear cache periodically
if st.button("Clear Cache"):
    st.cache_data.clear()
    st.rerun()
```

### Async Operations

```python
import asyncio

async def fetch_data():
    # Async operations
    pass

# Run in Streamlit
if st.button("Fetch Data"):
    asyncio.run(fetch_data())
```

## Security Best Practices

1. **Never commit secrets** to GitHub
2. Use environment variables untuk sensitive data
3. Implement rate limiting untuk public APIs
4. Validate all user inputs
5. Use HTTPS only (automatic dengan Streamlit Cloud)

## Backup & Recovery

1. Regular backup dari GitHub repository
2. Export critical data periodically
3. Document all environment configurations
4. Keep changelog updated

## Contact Support

Jika ada issues dengan deployment:

- **Streamlit Community:** https://discuss.streamlit.io
- **GitHub Issues:** Create issue di repository
- **Email Author:** aryhharyanto@proton.me

---

**Last Updated:** 2026-01-29
**Author:** Ary HH
