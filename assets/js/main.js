// Game Manager Class
class GameManager {
    constructor() {
        this.initializeEventListeners();
        this.initializeMobileMenu();
        this.initializeGameControls();
    }
    
    initializeEventListeners() {
        // Initialize all game iframes
        document.querySelectorAll('.game-iframe').forEach(iframe => {
            iframe.addEventListener('load', this.onGameLoad);
        });
    }
    
    initializeMobileMenu() {
        const menuToggle = document.querySelector('.mobile-menu-toggle');
        const mainNav = document.querySelector('.main-nav');
        
        if (menuToggle && mainNav) {
            menuToggle.addEventListener('click', () => {
                mainNav.classList.toggle('active');
            });
            
            // Close menu when clicking outside
            document.addEventListener('click', (e) => {
                if (!menuToggle.contains(e.target) && !mainNav.contains(e.target)) {
                    mainNav.classList.remove('active');
                }
            });
        }
    }
    
    initializeGameControls() {
        // Fullscreen functionality
        document.querySelectorAll('.fullscreen-btn').forEach(btn => {
            btn.addEventListener('click', this.toggleFullscreen);
        });
        
        // Game restart functionality  
        document.querySelectorAll('.refresh-btn').forEach(btn => {
            btn.addEventListener('click', this.refreshGame);
        });
        
        // Play now buttons
        document.querySelectorAll('.play-now-btn').forEach(btn => {
            btn.addEventListener('click', this.playGame);
        });
    }
    
    onGameLoad(event) {
        const iframe = event.target;
        iframe.classList.add('loaded');
        
        // Remove loading indicator if present
        const loadingIndicator = iframe.parentElement.querySelector('.loading-indicator');
        if (loadingIndicator) {
            loadingIndicator.style.display = 'none';
        }
    }
    
    toggleFullscreen(event) {
        const gameContainer = event.target.closest('.game-frame-container, .game-container');
        const iframe = gameContainer.querySelector('iframe');
        
        if (!document.fullscreenElement) {
            if (gameContainer.requestFullscreen) {
                gameContainer.requestFullscreen();
            } else if (gameContainer.mozRequestFullScreen) {
                gameContainer.mozRequestFullScreen();
            } else if (gameContainer.webkitRequestFullscreen) {
                gameContainer.webkitRequestFullscreen();
            } else if (gameContainer.msRequestFullscreen) {
                gameContainer.msRequestFullscreen();
            }
        } else {
            if (document.exitFullscreen) {
                document.exitFullscreen();
            } else if (document.mozCancelFullScreen) {
                document.mozCancelFullScreen();
            } else if (document.webkitExitFullscreen) {
                document.webkitExitFullscreen();
            } else if (document.msExitFullscreen) {
                document.msExitFullscreen();
            }
        }
    }
    
    refreshGame(event) {
        const gameContainer = event.target.closest('.game-frame-container, .game-container');
        const iframe = gameContainer.querySelector('iframe');
        const currentSrc = iframe.src;
        
        // Show loading indicator
        iframe.classList.remove('loaded');
        const loadingIndicator = gameContainer.querySelector('.loading-indicator');
        if (loadingIndicator) {
            loadingIndicator.style.display = 'flex';
        }
        
        // Reload iframe
        iframe.src = '';
        setTimeout(() => {
            iframe.src = currentSrc;
        }, 100);
    }
    
    playGame(event) {
        event.preventDefault();
        const gameUrl = event.target.getAttribute('href');
        if (gameUrl) {
            window.location.href = gameUrl;
        }
    }
}

// Smooth Scroll for anchor links
class SmoothScroll {
    constructor() {
        this.initializeScrolling();
    }
    
    initializeScrolling() {
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', function (e) {
                e.preventDefault();
                const target = document.querySelector(this.getAttribute('href'));
                if (target) {
                    target.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                }
            });
        });
    }
}

// Analytics and Performance
class Analytics {
    constructor() {
        this.trackPageView();
        this.trackGamePlays();
    }
    
    trackPageView() {
        // Track page view (integrate with Google Analytics if needed)
        if (typeof gtag !== 'undefined') {
            gtag('event', 'page_view', {
                page_title: document.title,
                page_location: window.location.href,
                page_path: window.location.pathname
            });
        }
    }
    
    trackGamePlays() {
        document.querySelectorAll('.game-card a, .play-now-btn').forEach(link => {
            link.addEventListener('click', (e) => {
                const gameName = e.target.closest('.game-card')?.querySelector('.game-card-title')?.textContent || 
                               e.target.getAttribute('data-game-name') || 
                               'Unknown Game';
                
                if (typeof gtag !== 'undefined') {
                    gtag('event', 'play_game', {
                        game_name: gameName,
                        event_category: 'engagement',
                        event_label: gameName
                    });
                }
            });
        });
    }
}

// Lazy Loading for Images
class LazyLoader {
    constructor() {
        this.images = document.querySelectorAll('img[data-src]');
        this.imageOptions = {
            threshold: 0.1,
            rootMargin: '50px'
        };
        this.initializeObserver();
    }
    
    initializeObserver() {
        if ('IntersectionObserver' in window) {
            const imageObserver = new IntersectionObserver((entries, observer) => {
                entries.forEach(entry => {
                    if (entry.isIntersecting) {
                        const img = entry.target;
                        img.src = img.dataset.src;
                        img.classList.add('loaded');
                        img.removeAttribute('data-src');
                        observer.unobserve(img);
                    }
                });
            }, this.imageOptions);
            
            this.images.forEach(img => imageObserver.observe(img));
        } else {
            // Fallback for older browsers
            this.images.forEach(img => {
                img.src = img.dataset.src;
                img.classList.add('loaded');
                img.removeAttribute('data-src');
            });
        }
    }
}

// Search Functionality
class GameSearch {
    constructor() {
        this.searchInput = document.querySelector('#game-search');
        this.gameCards = document.querySelectorAll('.game-card');
        
        if (this.searchInput) {
            this.initializeSearch();
        }
    }
    
    initializeSearch() {
        this.searchInput.addEventListener('input', (e) => {
            const searchTerm = e.target.value.toLowerCase();
            
            this.gameCards.forEach(card => {
                const title = card.querySelector('.game-card-title').textContent.toLowerCase();
                const category = card.querySelector('.game-card-category').textContent.toLowerCase();
                
                if (title.includes(searchTerm) || category.includes(searchTerm)) {
                    card.style.display = 'block';
                } else {
                    card.style.display = 'none';
                }
            });
        });
    }
}

// Initialize when DOM loads
document.addEventListener('DOMContentLoaded', () => {
    // Initialize all modules
    new GameManager();
    new SmoothScroll();
    new Analytics();
    new LazyLoader();
    new GameSearch();
    
    // Add loading class removal
    document.body.classList.add('loaded');
    
    // Console message
    console.log('🎮 Welcome to Kontext LoRa Gaming Hub! Enjoy our collection of free online games.');
});