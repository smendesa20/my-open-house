import re

with open('Shane_OpenHouse_SignIn_TABLET_FINAL.html', 'r', encoding='utf-8') as f:
    content = f.read()

logo_match = re.search(r'<img class=\"logo-exit\" src=\"(data:image/jpeg;base64,.*?)\">', content)
title_match = re.search(r'<img class=\"title-img\" src=\"(data:image/jpeg;base64,.*?)\">', content)

logo_src = logo_match.group(1) if logo_match else ''
title_src = title_match.group(1) if title_match else ''

new_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Open House Sign-In — Shane Mendes</title>
<script src="https://cdnjs.cloudflare.com/ajax/libs/qrcodejs/1.0.0/qrcode.min.js"></script>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;700;800;900&family=Lato:wght@300;400;700&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ 
    font-family: 'Montserrat', sans-serif; 
    background: #f4f7f6; 
    color: #333;
    display: flex;
    justify-content: center;
    align-items: center;
    min-height: 100vh;
    overflow-x: hidden;
  }}

  /* ── CONTAINERS ── */
  #app-container {{
    width: 100%;
    max-width: 800px;
    height: 90vh;
    max-height: 1100px;
    background: #fff;
    box-shadow: 0 10px 40px rgba(0,0,0,0.1);
    border-radius: 20px;
    display: flex;
    flex-direction: column;
    overflow: hidden;
    position: relative;
  }}

  .header-bar {{
    background: #fff; display: flex; align-items: center;
    justify-content: space-between; padding: 15px 32px;
    border-bottom: 4px solid #008B8B; flex-shrink: 0; gap: 16px;
    z-index: 10;
  }}
  .logo-exit {{ height: 60px; width: auto; object-fit: contain; flex-shrink: 0; }}
  .agent-info {{ display: flex; flex-direction: column; align-items: flex-end; gap: 3px; flex-shrink: 0; }}
  .agent-name {{ font-size: 18px; font-weight: 900; color: #111; letter-spacing: 0.5px; text-transform: uppercase; }}
  .agent-title {{ font-size: 9px; font-weight: 700; letter-spacing: 3px; text-transform: uppercase; color: #008B8B; }}
  .agent-web {{ font-size: 10px; color: #999; font-weight: 500; margin-top: 1px; }}

  /* ── SCREENS & ANIMATION ── */
  .screen-container {{
    flex: 1;
    position: relative;
    overflow: hidden;
    background: #fff;
  }}
  .screen {{ 
    position: absolute;
    top: 0; left: 0; right: 0; bottom: 0;
    display: flex;
    flex-direction: column;
    padding: 40px 50px;
    opacity: 0;
    transform: translateX(50px);
    pointer-events: none;
    transition: all 0.4s ease-in-out;
    overflow-y: auto;
  }}
  .screen.active {{ 
    opacity: 1;
    transform: translateX(0);
    pointer-events: auto;
  }}
  .screen.exit {{
    transform: translateX(-50px);
    opacity: 0;
  }}

  /* ── TYPOGRAPHY & ELEMENTS ── */
  h1.step-title {{
    font-weight: 900; font-size: 36px; color: #008B8B; 
    margin-bottom: 10px; text-transform: uppercase; letter-spacing: 2px;
  }}
  p.step-subtitle {{
    font-size: 16px; color: #666; margin-bottom: 40px; font-weight: 500; line-height: 1.5;
  }}

  .input-group {{
    margin-bottom: 30px;
  }}
  .input-group label {{
    display: block; font-size: 12px; font-weight: 800; letter-spacing: 2px; 
    text-transform: uppercase; color: #111; margin-bottom: 8px;
  }}
  .input-group input[type="text"], .input-group input[type="email"], .input-group input[type="tel"], .input-group textarea {{
    width: 100%; border: none; border-bottom: 2.5px solid #ccc; 
    padding: 12px 0 8px; font-family: 'Lato', sans-serif; font-size: 22px; 
    font-weight: 700; color: #000; background: transparent; outline: none; transition: border-color 0.2s;
  }}
  .input-group input:focus, .input-group textarea:focus {{
    border-bottom-color: #008B8B;
  }}
  .input-group textarea {{
    resize: vertical;
    min-height: 80px;
  }}

  .radio-grid {{
    display: grid; grid-template-columns: 1fr; gap: 15px; margin-bottom: 30px;
  }}
  .radio-opt {{
    display: flex; align-items: center; gap: 15px; border: 2px solid #eee; 
    border-radius: 12px; padding: 16px 20px; cursor: pointer; transition: all 0.2s;
  }}
  .radio-opt:hover {{ border-color: #008B8B; background: #f0fafa; }}
  .radio-opt.selected {{ border-color: #008B8B; background: #e0f4f4; }}
  .radio-opt input[type=radio] {{ 
    appearance: none; width: 22px; height: 22px; border: 2px solid #008B8B; 
    border-radius: 50%; flex-shrink: 0; position: relative; cursor: pointer; 
  }}
  .radio-opt input[type=radio]:checked::after {{ 
    content: ''; position: absolute; inset: 3px; background: #008B8B; border-radius: 50%; 
  }}
  .radio-opt span {{ font-size: 16px; font-weight: 600; color: #333; line-height: 1.3; }}

  /* ── NAVIGATION ── */
  .nav-buttons {{
    display: flex; justify-content: space-between; align-items: center; 
    margin-top: auto; padding-top: 30px; border-top: 1px solid #eee;
  }}
  .btn {{
    font-family: 'Montserrat', sans-serif; font-size: 16px; font-weight: 800; 
    letter-spacing: 2px; text-transform: uppercase; border: none; border-radius: 10px; 
    padding: 16px 32px; cursor: pointer; transition: all 0.2s;
  }}
  .btn-primary {{
    background: #008B8B; color: #fff;
  }}
  .btn-primary:hover {{ background: #006B6B; transform: translateY(-2px); box-shadow: 0 4px 12px rgba(0,139,139,0.3); }}
  .btn-secondary {{
    background: transparent; color: #999; border: 2px solid #ddd;
  }}
  .btn-secondary:hover {{ color: #555; border-color: #999; }}
  
  .error-msg {{
    color: #e74c3c; font-size: 13px; font-weight: 600; margin-top: 5px; display: none;
  }}
  .input-group.error .error-msg {{ display: block; }}
  .input-group.error input {{ border-bottom-color: #e74c3c; }}

  /* ── THANK YOU SCREEN ── */
  #thankYouScreen {{
    text-align: center; justify-content: center; align-items: center;
  }}
  .ty-title {{ font-weight: 900; font-size: 42px; color: #008B8B; letter-spacing: 3px; text-transform: uppercase; margin-bottom: 10px; }}
  .ty-sub {{ font-size: 18px; color: #555; font-weight: 500; line-height: 1.6; margin-bottom: 30px; }}
  
  .qr-placeholder {{
    width: 250px; height: 250px; background: #eee; border: 2px dashed #ccc; 
    display: flex; justify-content: center; align-items: center; border-radius: 10px;
    margin: 0 auto 30px; color: #999; font-weight: 600; text-align: center; padding: 20px;
  }}
  .qr-image {{
    width: 250px; height: 250px; object-fit: contain; margin: 0 auto 30px; display: none;
  }}

  .footer {{ 
    background: #fff; border-top: 3px solid #008B8B; padding: 15px 32px; 
    display: flex; justify-content: space-between; align-items: center; flex-shrink: 0; 
  }}
  .footer-left {{ display: flex; gap: 24px; align-items: center; flex-wrap: wrap; }}
  .footer-item {{ font-size: 11px; color: #555; font-weight: 600; }}
  .footer-item strong {{ color: #008B8B; }}
  .footer-right {{ font-size: 9px; color: #bbb; letter-spacing: 1px; text-transform: uppercase; font-weight: 600; text-align: right; line-height: 1.5; }}

  /* ── VIEW ALL SCREEN ── */
  #viewAllScreen {{ overflow-y: auto; padding: 30px; }}
  .va-header {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; border-bottom: 2px solid #008B8B; padding-bottom: 15px; }}
  .va-title {{ font-size: 24px; font-weight: 900; color: #008B8B; text-transform: uppercase; }}
  .entry-card {{ border: 1.5px solid #e5e5e5; border-radius: 10px; padding: 15px; margin-bottom: 15px; background: #fafafa; }}
  .entry-num {{ font-size: 11px; font-weight: 800; color: #008B8B; margin-bottom: 10px; border-bottom: 1px solid #ddd; padding-bottom: 5px; }}
  .entry-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 8px 15px; }}
  .entry-field {{ font-size: 13px; color: #333; }}
  .entry-field span {{ font-weight: 700; color: #111; display: inline-block; width: 120px; }}
  .entry-full {{ grid-column: 1 / -1; font-size: 13px; color: #333; margin-top: 5px; background: #fff; padding: 8px; border-radius: 6px; border: 1px solid #eee; }}
  .entry-full span {{ font-weight: 700; color: #111; display: block; margin-bottom: 4px; }}
  
  @media (max-width: 600px) {{
    .screen {{ padding: 30px 20px; }}
    h1.step-title {{ font-size: 28px; }}
    .footer {{ flex-direction: column; gap: 10px; text-align: center; }}
    .footer-right {{ text-align: center; }}
    .entry-grid {{ grid-template-columns: 1fr; }}
  }}
</style>
</head>
<body>

<div id="app-container">
  
  <div class="header-bar">
    <img class="logo-exit" src="{logo_src}" alt="Exit Realty Hare (Peel)">
    <div class="agent-info">
      <div class="agent-name">Shane Mendes</div>
      <div class="agent-title">REALTOR&reg;</div>
      <div class="agent-web">shanesellshomes.ca</div>
    </div>
  </div>

  <div class="screen-container">

    <!-- STEP 1: WELCOME -->
    <div id="step1" class="screen active">
      <h1 class="step-title">Welcome!</h1>
      <p class="step-subtitle">Thank you for stopping by today. Please sign in below.</p>
      
      <div class="input-group" id="group_name">
        <label>Full Name(s) *</label>
        <input type="text" id="f_name" placeholder="John &amp; Jane Doe">
        <div class="error-msg">Please enter your name</div>
      </div>

      <div class="nav-buttons" style="justify-content: flex-end;">
        <button class="btn btn-primary" onclick="nextStep(1, 2)">Next &#8594;</button>
      </div>
    </div>

    <!-- STEP 2: CONTACT INFO -->
    <div id="step2" class="screen">
      <h1 class="step-title">Contact Info</h1>
      <p class="step-subtitle">How can we reach you with updates?</p>
      
      <div class="input-group" id="group_email">
        <label>Email Address *</label>
        <input type="email" id="f_email" placeholder="you@example.com">
        <div class="error-msg">Please enter a valid email</div>
      </div>

      <div class="input-group">
        <label>Phone Number (Optional)</label>
        <input type="tel" id="f_phone" placeholder="(555) 123-4567">
      </div>

      <div class="input-group">
        <label>How do you like being contacted?</label>
        <div class="radio-grid" style="grid-template-columns: 1fr 1fr 1fr;">
          <label class="radio-opt"><input type="radio" name="pref_contact" value="Email"><span>Email</span></label>
          <label class="radio-opt"><input type="radio" name="pref_contact" value="Text"><span>Text</span></label>
          <label class="radio-opt"><input type="radio" name="pref_contact" value="Phone"><span>Phone</span></label>
        </div>
      </div>

      <div class="nav-buttons">
        <button class="btn btn-secondary" onclick="prevStep(2, 1)">&#8592; Back</button>
        <button class="btn btn-primary" onclick="nextStep(2, 3)">Next &#8594;</button>
      </div>
    </div>

    <!-- STEP 3: JOURNEY -->
    <div id="step3" class="screen">
      <h1 class="step-title">Your Journey</h1>
      <p class="step-subtitle">Where are you in your real estate journey?</p>
      
      <div class="radio-grid">
        <label class="radio-opt"><input type="radio" name="journey" value="Just starting to explore"><span>Just starting to explore</span></label>
        <label class="radio-opt"><input type="radio" name="journey" value="Actively searching - not yet pre-approved"><span>Actively searching &mdash; not yet pre-approved</span></label>
        <label class="radio-opt"><input type="radio" name="journey" value="Pre-approved and ready to buy"><span>Pre-approved &amp; ready to buy</span></label>
        <label class="radio-opt"><input type="radio" name="journey" value="Looking to sell my current home"><span>Looking to sell my current home</span></label>
      </div>

      <div class="nav-buttons">
        <button class="btn btn-secondary" onclick="prevStep(3, 2)">&#8592; Back</button>
        <button class="btn btn-primary" onclick="nextStep(3, 4)">Next &#8594;</button>
      </div>
    </div>

    <!-- STEP 4: UPDATES & EDUCATION -->
    <div id="step4" class="screen">
      <h1 class="step-title">Stay Informed</h1>
      <p class="step-subtitle">Let us know how we can help.</p>

      <div class="input-group">
        <label>Would you like updates regarding this property?</label>
        <div class=\"radio-grid\" style=\"grid-template-columns: 1fr 1fr;\">
          <label class="radio-opt"><input type="radio" name="updates" value="Yes"><span>Yes</span></label>
          <label class="radio-opt"><input type="radio" name="updates" value="No"><span>No</span></label>
        </div>
      </div>

      <div class="input-group">
        <label>Has anyone taken the time to walk you through what it takes to buy a home in today's market?</label>
        <div class="radio-grid" style="grid-template-columns: 1fr 1fr;">
          <label class="radio-opt"><input type="radio" name="educated" value="Yes"><span>Yes</span></label>
          <label class="radio-opt"><input type="radio" name="educated" value="Not yet"><span>Not yet</span></label>
        </div>
      </div>

      <div class="nav-buttons">
        <button class="btn btn-secondary" onclick="prevStep(4, 3)">&#8592; Back</button>
        <button class="btn btn-primary" onclick="nextStep(4, 5)">Next &#8594;</button>
      </div>
    </div>

    <!-- STEP 5: GAME PLAN & CURIOSITY -->
    <div id="step5" class="screen">
      <h1 class="step-title">One Last Thing...</h1>
      <p class="step-subtitle">We'd love to hear your thoughts.</p>

      <div class="input-group">
        <label>What's the hardest part you found about buying a home in today's market?</label>
        <textarea id="f_hardest_part" placeholder="Share your thoughts..."></textarea>
      </div>

      <div class="input-group">
        <label>Would you like to have a 60-minute Buyer's Game Plan session to talk about the buyer's market, or discuss selling your home to buy this home?</label>
        <div class="radio-grid" style="grid-template-columns: 1fr 1fr;">
          <label class="radio-opt"><input type="radio" name="gameplan" value="Yes"><span>Yes, I'd like a session</span></label>
          <label class="radio-opt"><input type="radio" name="gameplan" value="No"><span>Maybe another time</span></label>
        </div>
      </div>

      <div class="nav-buttons">
        <button class="btn btn-secondary" onclick="prevStep(5, 4)">&#8592; Back</button>
        <button class="btn btn-primary" onclick="submitForm()">&#10003; Complete</button>
      </div>
    </div>

    <!-- STEP 6: THANK YOU -->
    <div id="thankYouScreen" class="screen">
      <div class="ty-title">Thank You!</div>
      <div class="ty-sub">Thank you for stopping by. We truly appreciate you coming out.</div>
      
      <!-- QR Code Placeholder/Image -->
      <img id="qrImage" class="qr-image" src="qrcode.png" alt="Contact Info QR Code" onerror="this.style.display='none'; document.getElementById('qrPlaceholder').style.display='flex';">
      <div id="qrPlaceholder" class="qr-placeholder" style="display:none;">
        [ PNG QR Code will go here. Please add your QR code image to the folder and name it 'qrcode.png' ]
      </div>

      <div class="nav-buttons" style="justify-content: center; gap: 20px; flex-wrap: wrap;">
        <button class="btn btn-primary" onclick="nextGuest()">&#8635; Next Guest</button>
        <button class="btn btn-secondary" onclick="showViewAll()">View All Sign-Ins</button>
      </div>
    </div>

    <!-- VIEW ALL SCREEN -->
    <div id="viewAllScreen" class="screen">
      <div class="va-header">
        <div class="va-title">Open House Sign-Ins</div>
        <button class="btn btn-secondary" style="padding: 8px 16px; font-size: 12px;" onclick="backToThankYou()">&#8592; Back</button>
      </div>
      <div id="entriesList"></div>
      <div style="margin-top: 20px; text-align: center;">
        <button class="btn" style="background: #fff; color: #e74c3c; border: 2px solid #e74c3c;" onclick="clearAll()">Clear All Entries</button>
      </div>
    </div>

  </div> <!-- End screen-container -->

  <div class="footer">
    <div class="footer-left">
      <div class="footer-item"><strong>Shane Mendes</strong> &nbsp;&middot;&nbsp; REALTOR&reg;</div>
      <div class="footer-item">&#128222; <strong>(905) 451-2390</strong></div>
      <div class="footer-item">&#127760; <strong>shanesellshomes.ca</strong></div>
    </div>
    <div class="footer-right">Exit Realty Hare (Peel), Brokerage<br>Independently Owned &amp; Operated</div>
  </div>

</div>

<script>
  let entries = JSON.parse(localStorage.getItem('openhouse_entries') || '[]');

  // Highlight selected radio buttons
  document.querySelectorAll('.radio-opt input[type="radio"]').forEach(radio => {{
    radio.addEventListener('change', function() {{
      let name = this.name;
      document.querySelectorAll(`input[name="${{name}}"]`).forEach(r => {{
        r.parentElement.classList.remove('selected');
      }});
      if(this.checked) this.parentElement.classList.add('selected');
    }});
  }});

  function validateStep(stepNum) {{
    let isValid = true;
    if (stepNum === 1) {{
      let nameInput = document.getElementById('f_name');
      if (!nameInput.value.trim()) {{
        document.getElementById('group_name').classList.add('error');
        isValid = false;
      }} else {{
        document.getElementById('group_name').classList.remove('error');
      }}
    }}
    if (stepNum === 2) {{
      let emailInput = document.getElementById('f_email');
      let emailRegex = /^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/;
      if (!emailRegex.test(emailInput.value.trim())) {{
        document.getElementById('group_email').classList.add('error');
        isValid = false;
      }} else {{
        document.getElementById('group_email').classList.remove('error');
      }}
    }}
    return isValid;
  }}

  function nextStep(current, next) {{
    if (!validateStep(current)) return;
    
    let currentScreen = document.getElementById('step' + current);
    let nextScreen = document.getElementById('step' + next);
    
    currentScreen.classList.remove('active');
    currentScreen.classList.add('exit');
    
    setTimeout(() => {{
      currentScreen.classList.remove('exit');
      nextScreen.classList.add('active');
    }}, 400); // Matches CSS transition
  }}

  function prevStep(current, prev) {{
    let currentScreen = document.getElementById('step' + current);
    let prevScreen = document.getElementById('step' + prev);
    
    currentScreen.classList.remove('active');
    prevScreen.classList.add('active');
  }}

  function getRadio(name) {{
    var el = document.querySelector('input[name="' + name + '"]:checked');
    return el ? el.value : 'Not answered';
  }}

  function submitForm() {{
    var entry = {{
      num: entries.length + 1,
      time: new Date().toLocaleTimeString('en-CA', {{hour: '2-digit', minute:'2-digit'}}),
      name:    document.getElementById('f_name').value.trim(),
      email:   document.getElementById('f_email').value.trim(),
      phone:   document.getElementById('f_phone').value.trim() || 'Not provided',
      pref_contact: getRadio('pref_contact'),
      journey: getRadio('journey'),
      updates: getRadio('updates'),
      educated: getRadio('educated'),
      hardest_part: document.getElementById('f_hardest_part').value.trim() || 'Not provided',
      gameplan: getRadio('gameplan')
    }};

    entries.push(entry);
    localStorage.setItem('openhouse_entries', JSON.stringify(entries));

    // Hide step 5 and show Thank You
    let currentScreen = document.getElementById('step5');
    currentScreen.classList.remove('active');
    currentScreen.classList.add('exit');
    
    setTimeout(() => {{
      currentScreen.classList.remove('exit');
      document.getElementById('thankYouScreen').classList.add('active');
      
      let qrImg = document.getElementById('qrImage');
      if (qrImg.complete) {{
          if (qrImg.naturalHeight === 0) {{
              qrImg.style.display = 'none';
              document.getElementById('qrPlaceholder').style.display = 'flex';
          }} else {{
              qrImg.style.display = 'block';
          }}
      }}
    }}, 400);
  }}

  function nextGuest() {{
    // Clear all inputs
    document.querySelectorAll('input[type="text"], input[type="email"], input[type="tel"], textarea').forEach(el => el.value = '');
    document.querySelectorAll('input[type=radio]').forEach(el => {{
      el.checked = false;
      el.parentElement.classList.remove('selected');
    }});
    
    document.querySelectorAll('.screen').forEach(s => s.classList.remove('active', 'exit'));
    document.getElementById('step1').classList.add('active');
  }}

  function showViewAll() {{
    var list = document.getElementById('entriesList');

    if (entries.length === 0) {{
      list.innerHTML = '<div class="no-entries" style="text-align:center; color:#999; margin:40px 0;">No sign-ins yet today.</div>';
    }} else {{
      list.innerHTML = entries.map(function(e) {{
        return '<div class="entry-card">' +
          '<div class="entry-num">Guest #' + e.num + ' &nbsp;&middot;&nbsp; ' + e.time + '</div>' +
          '<div class="entry-grid">' +
            '<div class="entry-field"><span>Name:</span> ' + e.name + '</div>' +
            '<div class="entry-field"><span>Email:</span> ' + e.email + '</div>' +
            '<div class="entry-field"><span>Phone:</span> ' + e.phone + '</div>' +
            '<div class="entry-field"><span>Pref Contact:</span> ' + e.pref_contact + '</div>' +
            '<div class="entry-field"><span>Updates:</span> ' + e.updates + '</div>' +
            '<div class="entry-field"><span>Educated:</span> ' + e.educated + '</div>' +
            '<div class="entry-full"><span>Journey:</span> ' + e.journey + '</div>' +
            '<div class="entry-full"><span>Hardest Part:</span> ' + e.hardest_part + '</div>' +
            '<div class="entry-full"><span>Game Plan:</span> ' + e.gameplan + '</div>' +
          '</div>' +
        '</div>';
      }}).join('');
    }}
    
    document.querySelectorAll('.screen').forEach(s => s.classList.remove('active'));
    document.getElementById('viewAllScreen').classList.add('active');
  }}

  function backToThankYou() {{ 
    document.querySelectorAll('.screen').forEach(s => s.classList.remove('active'));
    document.getElementById('thankYouScreen').classList.add('active'); 
  }}

  function clearAll() {{
    if(confirm('Are you sure you want to clear all sign-in entries? This cannot be undone.')) {{
      entries = [];
      localStorage.removeItem('openhouse_entries');
      showViewAll();
    }}
  }}
</script>
</body>
</html>"""

with open('Shane_OpenHouse_SignIn_TABLET_FINAL.html', 'w', encoding='utf-8') as f:
    f.write(new_html)

print("Re-written successfully!")
