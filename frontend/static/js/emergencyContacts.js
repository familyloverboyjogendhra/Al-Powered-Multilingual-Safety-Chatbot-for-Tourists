async function fetchJSON(url) {
  const resp = await fetch(url, {credentials: 'same-origin'});
  
  // Handle redirect responses (likely login required)
  if (resp.status === 302 || resp.redirected) {
    throw new Error('Authentication required. Please log in to access emergency contacts.');
  }
  
  if (!resp.ok) {
    const errorText = await resp.text().catch(() => resp.statusText);
    // Check if it's an HTML error page
    if (errorText.trim().startsWith('<!doctype') || errorText.trim().startsWith('<html')) {
      throw new Error(`Server returned HTML instead of JSON (Status: ${resp.status}). Please refresh the page or log in.`);
    }
    throw new Error(`Server error ${resp.status}: ${errorText.substring(0, 100)}`);
  }
  
  try {
    return await resp.json();
  } catch (e) {
    throw new Error('Invalid response format from server. Please refresh the page.');
  }
}

function makeButton(label, onClick) {
  const btn = document.createElement('button');
  btn.type = 'button';
  btn.textContent = label;
  btn.setAttribute('aria-label', label);
  btn.style.padding = '8px 12px';
  btn.style.border = '1px solid #ddd';
  btn.style.borderRadius = '4px';
  btn.style.background = '#fff';
  btn.style.color = '#333';
  btn.style.fontWeight = '600';
  btn.style.cursor = 'pointer';
  btn.addEventListener('mouseover', () => { btn.style.background = '#f6f6f6'; });
  btn.addEventListener('mouseout', () => { btn.style.background = '#fff'; });
  btn.addEventListener('click', onClick);
  return btn;
}

function renderPlaceDetails(data) {
  const container = document.getElementById('place-details');
  container.innerHTML = '';

  if (!data || data.error) {
    const errorMsg = data && data.isHtml ? data.error : (data && data.error ? data.error : 'No details available.');
    container.innerHTML = `<div style="padding:12px; border-radius:6px; background:#fff5f5; border:1px solid #f6c2c2; color:#a33;">${errorMsg}</div>`;
    return;
  }

  let noteHtml = '';
  if (data.note) {
    noteHtml = `<div style="margin-bottom:10px; padding:10px; background:#fff8e1; border-left:4px solid #ffc107; border-radius:4px;"><strong>Note:</strong> ${data.note}</div>`;
  }

  container.innerHTML = `
    <div style="margin-bottom: 20px; padding: 16px; border:1px solid #eee; border-radius:8px; background:#fff; box-shadow:0 1px 3px rgba(0,0,0,0.05);">
      <h3 style="margin:0 0 8px 0; color:#333;">${data.place}</h3>
      ${noteHtml}
      <div style="display:grid; grid-template-columns: repeat(auto-fit, minmax(180px,1fr)); gap:12px;">
        <div style="padding:12px; background:#f8f9fa; border-left:4px solid #667eea; border-radius:4px;"><strong style="display:block;color:#333">Police</strong><div style="font-size:16px;color:#667eea;font-weight:700">${data.police}</div></div>
        <div style="padding:12px; background:#f8f9fa; border-left:4px solid #667eea; border-radius:4px;"><strong style="display:block;color:#333">Ambulance</strong><div style="font-size:16px;color:#667eea;font-weight:700">${data.ambulance}</div></div>
        <div style="padding:12px; background:#f8f9fa; border-left:4px solid #667eea; border-radius:4px;"><strong style="display:block;color:#333">Fire</strong><div style="font-size:16px;color:#667eea;font-weight:700">${data.fire}</div></div>
        <div style="padding:12px; background:#f8f9fa; border-left:4px solid #667eea; border-radius:4px;"><strong style="display:block;color:#333">General Emergency</strong><div style="font-size:16px;color:#667eea;font-weight:700">${data.general}</div></div>
      </div>
    </div>
  `;
}

async function loadCountries() {
  try {
    const data = await fetchJSON('/api/emergency/countries');
    const container = document.getElementById('country-buttons');
    container.innerHTML = '';
    if (!data || !data.countries || data.countries.length === 0) {
      container.innerHTML = '<em>No countries available</em>';
      return;
    }

    container.style.maxHeight = '260px';
    container.style.overflowY = 'auto';
    data.countries.forEach((c) => {
      const btn = makeButton(c, () => fetchPlace(c));
      container.appendChild(btn);
    });
  } catch (err) {
    console.error('Failed to load countries', err);
  }
}

async function loadCities() {
  try {
    const data = await fetchJSON('/api/emergency/cities');
    const container = document.getElementById('city-buttons');
    container.innerHTML = '';
    const cities = Object.keys(data.cityAliases || {});
    if (cities.length === 0) {
      container.innerHTML = '<em>No city aliases available</em>';
      return;
    }

    container.style.maxHeight = '360px';
    container.style.overflowY = 'auto';
    cities.forEach((city) => container.appendChild(makeButton(city, () => fetchPlace(city))));
  } catch (err) {
    console.error('Failed to load cities', err);
  }
}

async function loadPlaces() {
  try {
    const data = await fetchJSON('/api/emergency/places');
    const container = document.getElementById('place-buttons');
    container.innerHTML = '';
    if (!data || !data.places || data.places.length === 0) {
      container.innerHTML = '<em>No places available</em>';
      return;
    }

    container.style.maxHeight = '360px';
    container.style.overflowY = 'auto';
    data.places.forEach((p) => {
      const label = p.place + (p.city ? (' — ' + p.city) : (p.country ? (' — ' + p.country) : ''));
      container.appendChild(makeButton(label, () => fetchPlace(p.place)));
    });
  } catch (err) {
    console.error('Failed to load places', err);
  }
}

async function fetchPlace(place) {
  try {
    const params = new URLSearchParams({place});
    const data = await fetchJSON('/api/emergency/place?' + params.toString());
    renderPlaceDetails(data);
  } catch (err) {
    console.error('Failed to fetch place details', err);
    
    // Determine the best error message
    const errorMessage = err.message || 'Unknown error';
    let userMessage;
    
    if (errorMessage.includes('Authentication') || errorMessage.includes('log in')) {
      userMessage = 'Please log in to view emergency contacts. <a href="/login" style="color: #667eea; text-decoration: underline;">Go to Login</a>';
    } else if (errorMessage.includes('HTML instead of JSON')) {
      userMessage = 'Session expired or not logged in. Please <a href="/login" style="color: #667eea; text-decoration: underline;">log in again</a>.';
    } else if (errorMessage.includes('Database')) {
      userMessage = 'Database connection error. Please refresh the page or try again later.';
    } else if (errorMessage.includes('404')) {
      userMessage = 'Place not found. Please check the spelling and try again.';
    } else {
      userMessage = 'Unable to retrieve details at this time. Please ensure you are logged in and try again.';
    }
    
    renderPlaceDetails({error: userMessage, isHtml: true});
  }
}

document.addEventListener('DOMContentLoaded', function() {
  loadCountries();
  loadCities();
  loadPlaces();

  const searchForm = document.querySelector('form[method="GET"]');
  const input = document.getElementById('emergency-search-input');
  if (searchForm && input) {
    input.addEventListener('keydown', function(e) {
      if (e.key === 'Enter') {
        return;
      }
    });
  }
});

window.fetchPlace = fetchPlace;