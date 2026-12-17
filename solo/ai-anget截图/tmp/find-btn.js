JSON.stringify(Array.from(document.querySelectorAll('button')).map(b => ({t: b.textContent.trim().slice(0,20), disabled: b.disabled, visible: b.offsetParent !== null})))
