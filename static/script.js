document.addEventListener('DOMContentLoaded', () => {
	const algorithmInfo = {
		caesar: {
			title: 'Caesar Cipher',
			description: 'Pergeseran alfabet sederhana yang mudah dipahami dan cepat untuk demonstrasi dasar.',
			strength: 'Sangat cocok untuk belajar konsep shift dan modulo.'
		},
		vigenere: {
			title: 'Vigenere Cipher',
			description: 'Kunci berulang membuat pola sandi lebih variatif dibanding Caesar.',
			strength: 'Bagus untuk menunjukkan penggunaan kata kunci.'
		},
		affine: {
			title: 'Affine Cipher',
			description: 'Menggabungkan perkalian dan penjumlahan modulo untuk transformasi alfabet.',
			strength: 'Menunjukkan operasi matematika yang lebih kaya daripada shift biasa.'
		},
		hill: {
				title: 'Hill Cipher',
				description: 'Memproses blok huruf dengan matriks n x n agar pola lebih kompleks.',
			strength: 'Bagus untuk visualisasi aljabar linear pada kriptografi klasik.'
		},
		playfair: {
			title: 'Playfair Cipher',
			description: 'Cipher digraf yang menukar pasangan huruf berdasarkan matriks 5x5.',
			strength: 'Lebih menarik karena bekerja per pasangan huruf.'
		}
	};

	const algorithmSelect = document.querySelector('[data-algorithm-select]');
	const algorithmTitle = document.querySelector('#algorithm-title');
	const algorithmDescription = document.querySelector('#algorithm-description');
	const algorithmStrength = document.querySelector('#algorithm-strength');
	const panels = document.querySelectorAll('[data-algorithm-panel]');
	const chips = document.querySelectorAll('[data-algorithm-chip]');
	const counter = document.querySelector('[data-char-counter]');
	const textArea = document.querySelector('#text');
	const sampleButtons = document.querySelectorAll('[data-sample-target]');
	const copyButtons = document.querySelectorAll('[data-copy-result]');
	const downloadButtons = document.querySelectorAll('[data-download-result]');
	const toastElement = document.querySelector('[data-copy-toast]');
	const historyFilter = document.querySelector('[data-history-filter]');
	const historyRows = document.querySelectorAll('[data-history-row]');
	const historyEmpty = document.querySelector('[data-history-empty]');
	const clearButtons = document.querySelectorAll('[data-clear-history]');
	const resetButton = document.querySelector('[data-reset-form]');
	const scrollTargets = document.querySelectorAll('[data-scroll-target]');

	const toast = toastElement && window.bootstrap ? new bootstrap.Toast(toastElement, { delay: 1800 }) : null;

	const updateCharCounter = () => {
		if (!textArea || !counter) {
			return;
		}

		counter.textContent = `${textArea.value.length} karakter`;
	};

	const updateAlgorithmUI = () => {
		if (!algorithmSelect) {
			return;
		}

		const selected = algorithmSelect.value;
		const meta = algorithmInfo[selected];

		if (algorithmTitle && meta) {
			algorithmTitle.textContent = meta.title;
		}

		if (algorithmDescription && meta) {
			algorithmDescription.textContent = meta.description;
		}

		if (algorithmStrength && meta) {
			algorithmStrength.textContent = meta.strength;
		}

		panels.forEach((panel) => {
			panel.classList.toggle('d-none', panel.dataset.algorithmPanel !== selected);
		});

		chips.forEach((chip) => {
			chip.style.opacity = chip.dataset.algorithm === selected ? '1' : '0.65';
			chip.style.transform = chip.dataset.algorithm === selected ? 'translateY(-2px)' : 'none';
		});
	};

	const syncSampleButtons = () => {
		sampleButtons.forEach((button) => {
			button.addEventListener('click', () => {
				const selector = button.dataset.sampleTarget;
				const target = selector ? document.querySelector(selector) : null;

				if (target) {
					target.value = button.dataset.sample || '';
					target.dispatchEvent(new Event('input', { bubbles: true }));
					target.focus();
				}
			});
		});
	};

	const handleCopy = async (text) => {
		if (!text) {
			return;
		}

		try {
			if (navigator.clipboard && navigator.clipboard.writeText) {
				await navigator.clipboard.writeText(text);
			} else {
				const helper = document.createElement('textarea');
				helper.value = text;
				document.body.appendChild(helper);
				helper.select();
				document.execCommand('copy');
				helper.remove();
			}

			if (toast) {
				toast.show();
			}
		} catch (error) {
			console.error('Copy failed:', error);
		}
	};

	copyButtons.forEach((button) => {
		button.addEventListener('click', () => handleCopy(button.dataset.copyText || ''));
	});

	downloadButtons.forEach((button) => {
		button.addEventListener('click', () => {
			const text = button.dataset.downloadText || '';
			const fileName = button.dataset.downloadName || 'hasil.txt';
			const blob = new Blob([text], { type: 'text/plain;charset=utf-8' });
			const url = URL.createObjectURL(blob);
			const link = document.createElement('a');

			link.href = url;
			link.download = fileName;
			document.body.appendChild(link);
			link.click();
			link.remove();
			URL.revokeObjectURL(url);
		});
	});

	if (historyFilter) {
		historyFilter.addEventListener('input', () => {
			const query = historyFilter.value.trim().toLowerCase();
			let visibleCount = 0;

			historyRows.forEach((row) => {
				const match = row.dataset.search && row.dataset.search.toLowerCase().includes(query);
				row.classList.toggle('d-none', !match);
				if (match) {
					visibleCount += 1;
				}
			});

			if (historyEmpty) {
				historyEmpty.classList.toggle('d-none', visibleCount !== 0);
			}
		});
	}

	clearButtons.forEach((button) => {
		button.closest('form')?.addEventListener('submit', (event) => {
			const confirmed = window.confirm('Hapus seluruh riwayat proses?');
			if (!confirmed) {
				event.preventDefault();
			}
		});
	});

	if (resetButton && textArea) {
		resetButton.addEventListener('click', () => {
			textArea.value = '';
			updateCharCounter();
			textArea.focus();
		});
	}

	scrollTargets.forEach((button) => {
		button.addEventListener('click', () => {
			const target = document.querySelector(button.dataset.scrollTarget || '');
			if (target) {
				target.scrollIntoView({ behavior: 'smooth', block: 'start' });
			}
		});
	});

	if (algorithmSelect) {
		algorithmSelect.addEventListener('change', updateAlgorithmUI);
		updateAlgorithmUI();
	}

	if (textArea) {
		textArea.addEventListener('input', updateCharCounter);
		updateCharCounter();
	}

	syncSampleButtons();

	// Theme toggle: remember user preference and apply
	const themeToggleButtons = document.querySelectorAll('[data-theme-toggle]');

	function applyTheme(theme) {
		document.body.setAttribute('data-theme', theme);
		const emoji = theme === 'light' ? '🌞' : '🌙';
		themeToggleButtons.forEach(btn => btn.textContent = emoji);
		try { localStorage.setItem('ks_theme', theme); } catch (e) {}
	}

	function initTheme() {
		let saved = null;
		try { saved = localStorage.getItem('ks_theme'); } catch (e) { saved = null; }
		if (saved) {
			applyTheme(saved);
			return;
		}
		const prefersLight = window.matchMedia && window.matchMedia('(prefers-color-scheme: light)').matches;
		applyTheme(prefersLight ? 'light' : 'dark');
	}

	themeToggleButtons.forEach(btn => btn.addEventListener('click', () => {
		const current = document.body.getAttribute('data-theme') || 'dark';
		applyTheme(current === 'dark' ? 'light' : 'dark');
	}));

	initTheme();

	// Render math expressions using KaTeX (load katex then render)
	(function renderMath() {
		const katexScript = document.createElement('script');
		katexScript.src = 'https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/katex.min.js';
		katexScript.defer = true;
		katexScript.onload = () => {
			if (!window.katex) return;
			function isLikelyTex(s) {
				if (!s) return false;
				// heuristics: TeX commonly contains backslashes, ^, _ or \begin
				return /\\\\|\\begin|\\[a-zA-Z]+|\^|_|\{\}/.test(s) || s.indexOf('\\') !== -1;
			}
			document.querySelectorAll('.math-expression').forEach(el => {
				const tex = (el.getAttribute('data-tex') || el.textContent || '').trim();
				if (!isLikelyTex(tex)) {
					el.textContent = tex;
					return;
				}
				const display = el.classList.contains('math-display');
				try {
					window.katex.render(tex, el, {throwOnError: false, displayMode: display});
				} catch (err) {
					el.textContent = tex; // fallback
				}
			});
		};
		document.head.appendChild(katexScript);
	})();

	// Replay feature removed per user preference; no-op placeholder retained.
});