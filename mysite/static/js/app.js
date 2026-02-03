function fetchUserData() {
    const username = document.getElementById('username').value;
    fetch('/user-data/', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/x-www-form-urlencoded',
        },
        body: `username=${encodeURIComponent(username)}`
    }).then(response => response.json())
      .then(data => {
          document.getElementById('zipDisplay').innerHTML = data.zip_codes.map(zip => `${zip.zip_code} - ${zip.last_temp}°F`).join('<br>');
      });
}

function addZipCode() {
    const username = document.getElementById('username').value;
    const zipCode = document.getElementById('zipCode').value;
    fetch('/add-zip/', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/x-www-form-urlencoded',
        },
        body: `username=${encodeURIComponent(username)}&zip=${encodeURIComponent(zipCode)}`
    }).then(response => response.json())
      .then(data => {
          if (data.success) {
              fetchUserData(); // Refresh list
          } else {
              alert(data.error);
          }
      });
}
