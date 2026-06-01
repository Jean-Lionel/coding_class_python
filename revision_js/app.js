document.addEventListener('DOMContentLoaded', () => {
    const inputDisplay = document.getElementById('input');
    const historyDisplay = document.getElementById('history');
    
    let currentInput = '';
    let isDegrees = true; // Mode D or R
    let ans = 0;

    const keys = document.querySelectorAll('.key');

    keys.forEach(key => {
        key.addEventListener('click', () => {
            const val = key.getAttribute('data-val');
            const action = key.getAttribute('data-action');

            if (val !== null) {
                if (currentInput === 'Syntax Error' || currentInput === 'Math Error') {
                    currentInput = '';
                }
                currentInput += val;
                updateDisplay();
            } else if (action !== null) {
                handleAction(action);
            }
        });
    });

    function updateDisplay() {
        inputDisplay.innerText = currentInput || '0';
        
        // Add subtle animation
        inputDisplay.style.opacity = '0.5';
        setTimeout(() => {
            inputDisplay.style.opacity = '1';
        }, 50);
    }

    function handleAction(action) {
        if (currentInput === 'Syntax Error' || currentInput === 'Math Error') {
            if (action !== 'clear') {
                currentInput = '';
            }
        }

        switch (action) {
            case 'clear':
                currentInput = '';
                historyDisplay.innerText = '';
                updateDisplay();
                break;
            case 'del':
                if (currentInput.length > 0) {
                    currentInput = currentInput.slice(0, -1);
                }
                updateDisplay();
                break;
            case 'calc':
                if (currentInput) {
                    try {
                        const result = calculate(currentInput);
                        if (!isFinite(result) || isNaN(result)) {
                            throw new Error('Math Error');
                        }
                        historyDisplay.innerText = currentInput + '=';
                        currentInput = String(result);
                        ans = result;
                        updateDisplay();
                    } catch (error) {
                        if (error.message === 'Math Error') {
                            currentInput = 'Math Error';
                        } else {
                            currentInput = 'Syntax Error';
                        }
                        updateDisplay();
                    }
                }
                break;
        }
    }

    function calculate(expression) {
        let expr = expression;

        // Auto close parentheses
        let openParens = (expr.match(/\(/g) || []).length;
        let closeParens = (expr.match(/\)/g) || []).length;
        if (openParens > closeParens) {
            expr += ')'.repeat(openParens - closeParens);
        }

        // Replace display symbols with math parseable symbols
        expr = expr.replace(/×/g, '*');
        expr = expr.replace(/÷/g, '/');
        expr = expr.replace(/π/g, 'PI');
        expr = expr.replace(/Ans/g, 'Ans');
        expr = expr.replace(/²/g, '**2');
        expr = expr.replace(/\^\(/g, '**(');
        expr = expr.replace(/⁻¹/g, '**-1');
        expr = expr.replace(/√\(/g, 'sqrt(');
        expr = expr.replace(/×10\^/g, '*10**');
        expr = expr.replace(/°/g, ''); // Simplified, ignore degree symbol for now

        // Handle implicit multiplication: e.g. 2sin(30) -> 2*sin(30)
        // Number followed by function/variable/open paren
        expr = expr.replace(/(\d)(sin|cos|tan|log|ln|sqrt|PI|Ans|\()/g, '$1*$2');
        // Close paren followed by number/function/variable/open paren
        expr = expr.replace(/\)(\d|sin|cos|tan|log|ln|sqrt|PI|Ans|\()/g, ')*$1');

        const mathScope = {
            sin: (x) => isDegrees ? Math.sin(x * Math.PI / 180) : Math.sin(x),
            cos: (x) => isDegrees ? Math.cos(x * Math.PI / 180) : Math.cos(x),
            tan: (x) => {
                // handle tan(90) asymptote
                if (isDegrees && x % 180 === 90) return Infinity; 
                return isDegrees ? Math.tan(x * Math.PI / 180) : Math.tan(x);
            },
            log: Math.log10,
            ln: Math.log,
            sqrt: Math.sqrt,
            PI: Math.PI,
            Ans: ans
        };

        const argNames = Object.keys(mathScope);
        const argValues = Object.values(mathScope);

        const func = new Function(...argNames, 'return ' + expr);
        let result = func(...argValues);

        if(typeof result === 'number') {
            // Round to 10 decimal places to fix floating point errors
            return Math.round(result * 1e10) / 1e10;
        }
        return result;
    }
});
