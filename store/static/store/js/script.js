document.addEventListener('DOMContentLoaded', () => {
  // Product detail image gallery: clicking thumbnail swaps main image
  const thumbnails = document.querySelectorAll('.img-thumbnail');
  const mainImage = document.querySelector('.product-main-image');

  thumbnails.forEach(thumb => {
    thumb.addEventListener('click', () => {
      // Remove active class from all thumbnails
      thumbnails.forEach(t => t.classList.remove('active'));
      // Add active class to clicked thumbnail
      thumb.classList.add('active');
      // Change main image src
      mainImage.src = thumb.src;
    });
  });

  // Search auto-suggestions (example)
  const searchInput = document.getElementById('search-input');
  const suggestionBox = document.getElementById('suggestion-box');

  if (searchInput) {
    searchInput.addEventListener('input', () => {
      const query = searchInput.value.trim();
      if (query.length < 2) {
        suggestionBox.innerHTML = '';
        suggestionBox.style.display = 'none';
        return;
      }

      fetch(`/api/search/?q=${encodeURIComponent(query)}`)
        .then(response => response.json())
        .then(data => {
          if (data.length === 0) {
            suggestionBox.innerHTML = '<div class="list-group-item">No results</div>';
          } else {
            suggestionBox.innerHTML = data.map(item => 
              `<a href="/product/${item.id}/" class="list-group-item list-group-item-action">${item.name} - ₹${item.price}</a>`
            ).join('');
          }
          suggestionBox.style.display = 'block';
        })
        .catch(err => {
          suggestionBox.innerHTML = '<div class="list-group-item text-danger">Error loading suggestions</div>';
          suggestionBox.style.display = 'block';
        });
    });

    // Hide suggestions when clicking outside
    document.addEventListener('click', (e) => {
      if (!searchInput.contains(e.target) && !suggestionBox.contains(e.target)) {
        suggestionBox.style.display = 'none';
      }
    });
  }
});
