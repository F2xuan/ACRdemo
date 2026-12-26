const params = new URLSearchParams(location.search);
const name = params.get('name') || 'guest';
document.getElementById('greeting').innerHTML = `<h2>Hello ${name}</h2>`;
