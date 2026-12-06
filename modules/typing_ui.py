
import html, time
import streamlit as st
from database import query
from modules.calculations import calculate_result
from modules.review import analyze
from modules.typing_engine import save_result
from modules.ui import metric_card, show, section

MAX_DETAIL_ROWS = 300


def _mmss(sec):
    sec = int(sec)
    return f"{sec // 60:02d}:{sec % 60:02d}"


def settings_panel(prefix, default_minutes=1):
    """Time limit, backspace and sound choices. Backspace and sound are remembered in PostgreSQL."""
    uid = st.session_state.user["user_id"]
    row = query("SELECT sound_enabled,backspace_enabled FROM user_settings WHERE user_id=%s", (uid,))
    bs0 = bool(row[0]["backspace_enabled"]) if row else True
    snd0 = bool(row[0]["sound_enabled"]) if row else False

    with st.container(border=True):
        show('<div class="tw-panel-title">Test settings</div>')
        c1, c2, c3 = st.columns([2.2, 1, 1])

        minutes = c1.select_slider(
            "Time limit",
            options=[1, 2, 3, 5, 10, 15, 20, 30],
            value=default_minutes,
            key=f"{prefix}_minutes",
            format_func=lambda x: f"{x} min"
        )

        backspace = c2.radio(
            "Backspace",
            ["On", "Off"],
            index=0 if bs0 else 1,
            horizontal=True,
            key=f"{prefix}_backspace"
        ) == "On"

        sound = c3.radio(
            "Key sound",
            ["On", "Off"],
            index=0 if snd0 else 1,
            horizontal=True,
            key=f"{prefix}_sound"
        ) == "On"

    if backspace != bs0 or sound != snd0:
        query(
            """
            INSERT INTO user_settings
            (user_id, sound_enabled, backspace_enabled)
            VALUES (%s, %s, %s)
            ON CONFLICT (user_id) DO UPDATE SET
                sound_enabled = EXCLUDED.sound_enabled,
                backspace_enabled = EXCLUDED.backspace_enabled
            """,
            (uid, sound, backspace),
            False
        )

    return minutes, backspace, sound


def _already_saved(user_id, text):
    """Second line of defence against duplicate records: the same text from the same student seconds ago."""
    rows = query(
        """
        SELECT result_id
        FROM typing_results
        WHERE user_id = %s
          AND typed_text = %s
          AND completed_at >= NOW() - INTERVAL '20 seconds'
        LIMIT 1
        """,
        (user_id, text)
    )
    return bool(rows)


def _mistake_table(details):
    rows = []

    for d in details[:MAX_DETAIL_ROWS]:
        exp = d["expected_html"] or '<span class="none">-</span>'
        typ = d["typed_html"] or '<span class="none">(not typed)</span>'

        rows.append(
            f'<tr><td>{d["position"]}</td>'
            f'<td><span class="tw-tag {d["type"]}">{d["type"]}</span></td>'
            f'<td class="exp">{exp}</td>'
            f'<td class="typ">{typ}</td></tr>'
        )

    more = len(details) - MAX_DETAIL_ROWS
    note = (
        f'<tr><td colspan="4" class="none">...and {more} more mistakes</td></tr>'
        if more > 0 else ""
    )

    return (
        '<div class="tw-mtable-wrap"><table class="tw-mtable">'
        '<thead><tr><th>Word no.</th><th>Mistake</th>'
        '<th>Expected word</th><th>You typed</th></tr></thead>'
        '<tbody>' + "".join(rows) + note + '</tbody></table></div>'
    )


def show_result(saved):
    res, rev = saved["result"], saved["review"]

    if saved.get("save_error"):
        show(
            '<div class="tw-result"><h3>Test submitted</h3>'
            '<p>Your result is shown below, but it could not be saved.</p></div>'
        )
        st.error(f'Saving to PostgreSQL failed: {saved["save_error"]}')
    else:
        show(
            '<div class="tw-result"><h3>Test submitted</h3>'
            '<p>Your result has been saved to your account.</p></div>'
        )

    section("Result")
    bad = rev["mistakes"] > 0

    c = st.columns(4)

    metric_card(
        c[0], "Typing Speed (WPM)",
        f'{res["net_wpm"]:.1f}',
        f'raw speed {res["gross_wpm"]:.1f} WPM',
        "⚡"
    )

    metric_card(
        c[1], "Total Time Taken",
        _mmss(res["duration_seconds"]),
        f'of {_mmss(saved["limit"])} allowed',
        "⏱️"
    )

    metric_card(
        c[2], "Total Mistakes",
        rev["mistakes"],
        f'{rev["wrong"]} incorrect, {rev["missing"]} missing, {rev["extra"]} extra',
        "⚠️",
        bad=bad
    )

    metric_card(
        c[3], "Accuracy (%)",
        f'{res["accuracy"]:.1f}%',
        f'{res["correct_characters"]} of {res["total_characters"]} characters',
        "🎯"
    )

    c = st.columns(3)

    metric_card(
        c[0], "Correct Words",
        rev["correct_words"],
        "typed exactly right",
        "✅"
    )

    metric_card(
        c[1], "Incorrect Words",
        rev["wrong"],
        "typed wrongly",
        "❌",
        bad=rev["wrong"] > 0
    )

    metric_card(
        c[2], "Total Words",
        rev["total_words"],
        "words in the passage",
        "📄"
    )

    section("Mistakes Details")

    if not bad:
        show(
            '<div class="tw-nomistake">'
            'No mistakes. Every word you typed matches the passage.'
            '</div>'
        )
    else:
        show(
            f'''<div class="tw-mcounts">
            <span class="tw-tag Incorrect">{rev["wrong"]} incorrect words</span>
            <span class="tw-tag Missing">{rev["missing"]} missing words</span>
            <span class="tw-tag Extra">{rev["extra"]} extra words</span>
            </div>'''
        )

        show(_mistake_table(rev["details"]))

        section("Passage with mistakes highlighted")

        show(
            '''<div class="rv-legend">
            <span><b class="rv-bad">red letters</b> where you went wrong</span>
            <span><span class="rv-typed">word</span> what you typed</span>
            <span><span class="rv-skip">word</span> missing word</span>
            <span><span class="rv-extra">word</span> extra word</span>
            <span><span class="rv-pending">word</span> not reached</span>
            </div>'''
        )

        show(f'<div class="rv">{rev["html"]}</div>')

    if rev["pending"]:
        st.caption(
            f'{rev["pending"]} words at the end of the passage were not reached, '
            'so they are not counted as mistakes.'
        )


def _fragment(run_every):
    """st.fragment with a 1 second refresh (Streamlit 1.37+). Older versions get a timer that refreshes on each rerun."""
    frag = getattr(st, "fragment", None)
    return frag(run_every=run_every) if frag else (lambda f: f)


@_fragment(1)
def _clock(end_ts, total):
    left = max(0.0, end_ts - time.time())
    low = left <= 10

    if left <= 0:
        show(
            '<div class="tw-timer low"><div class="tw-timer-digits">'
            '00:00</div><div class="tw-timer-label">'
            'Time is up. Press Submit Test.</div></div>'
        )
    else:
        show(
            f'<div class="tw-timer{" low" if low else ""}">'
            f'<div class="tw-timer-digits">{_mmss(left + 0.99)}</div>'
            f'<div class="tw-timer-label">time left of {_mmss(total)}</div></div>'
        )


HELPER = """<script>
(function(){
  var doc; try{doc=window.parent.document;}catch(e){return;}
  var BS=__BS__,SND=__SND__,END=__END__,fired=false,ac=null;
  function ta(){return doc.querySelector('textarea[aria-label="Type here"]');}
  function beep(){
    if(!SND)return;
    try{var AC=window.parent.AudioContext||window.parent.webkitAudioContext;ac=ac||new AC();if(ac.state==='suspended')ac.resume();
      var o=ac.createOscillator(),g=ac.createGain();o.type='square';o.frequency.value=820+Math.random()*140;g.gain.value=0.035;
      o.connect(g);g.connect(ac.destination);o.start();g.gain.exponentialRampToValueAtTime(0.0001,ac.currentTime+0.04);o.stop(ac.currentTime+0.05);}catch(e){}
  }
  function bind(){
    var t=ta();if(!t||t.dataset.twBound)return;t.dataset.twBound='1';
    t.addEventListener('keydown',function(e){
      if(!BS&&(e.key==='Backspace'||e.key==='Delete')){e.preventDefault();return;}
      if(e.key.length===1||e.key==='Backspace'||e.key==='Enter')beep();
    });
    ['paste','drop','cut'].forEach(function(n){t.addEventListener(n,function(e){e.preventDefault();});});
    t.setAttribute('spellcheck','false');
  }
  setInterval(function(){
    try{
      bind();
      if(!fired&&Date.now()>=END){
        fired=true;var t=ta();if(t)t.blur();
        setTimeout(function(){
          var b=[].slice.call(doc.querySelectorAll('button')).filter(function(x){return x.innerText.trim()==='Submit Test';})[0];
          if(b)b.click();
        },600);
      }
    }catch(e){}
  },250);
})();
</script>"""


def _helper(backspace, sound, end_ts):
    """Best-effort extras (backspace off, key sound, no paste, auto submit at time up). The test works without them."""
    try:
        import streamlit.components.v1 as components
        components.html(
            HELPER.replace("__BS__", "true" if backspace else "false")
            .replace("__SND__", "true" if sound else "false")
            .replace("__END__", str(int(end_ts * 1000))),
            height=0
        )
    except Exception:
        pass


def _start(rkey, skey, tkey, wkey):
    st.session_state.pop(rkey, None)
    st.session_state.pop(wkey, None)
    st.session_state[tkey] = ""
    st.session_state[skey] = time.time()


def _again(rkey, skey, tkey, wkey):
    for k in (rkey, skey, wkey):
        st.session_state.pop(k, None)

    st.session_state[tkey] = ""


def _submit(reference, passage_id, difficulty, minutes, source, rkey, skey, tkey, wkey):
    """Runs when Submit Test is pressed: scores the test, then saves it. The result is shown even if saving fails."""
    started = st.session_state.get(skey)
    text = st.session_state.get(tkey, "") or ""

    if not started:
        return

    if not text.strip():
        st.session_state[wkey] = True
        return

    user_id = st.session_state.user["user_id"]
    elapsed = min(max(time.time() - started, 1.0), minutes * 60)

    result = calculate_result(reference, text, elapsed)

    saved = {
        "result": result,
        "review": analyze(reference, " ".join(text.split())),
        "limit": minutes * 60,
        "save_error": None
    }

    st.session_state[rkey] = saved
    st.session_state.pop(skey, None)

    try:
        try:
            duplicate = _already_saved(user_id, text)
        except Exception:
            duplicate = False

        if not duplicate:
            pid = passage_id() if callable(passage_id) else passage_id
            save_result(user_id, pid, result, "English", difficulty, minutes, source)

    except Exception as e:
        saved["save_error"] = str(e)


def typing_session(reference, passage_id, difficulty, minutes, key, source="standard", backspace=True, sound=False):
    """Typing test built from normal Streamlit widgets: Start Test -> type -> Submit Test -> result.
    No mistakes are shown while typing. After submit the full result section is always shown and the
    result is saved to PostgreSQL once. passage_id may be an int, None, or a function that creates the passage row."""

    reference = " ".join(str(reference).split())

    rkey, skey, tkey, wkey = (
        f"last_result_{key}",
        f"tw_start_{key}",
        f"tw_text_{key}",
        f"tw_empty_{key}"
    )

    saved, started = st.session_state.get(rkey), st.session_state.get(skey)

    if saved:
        st.button(
            "Take another test",
            type="primary",
            key=f"again_{key}",
            on_click=_again,
            args=(rkey, skey, tkey, wkey)
        )
        show_result(saved)
        return

    if not started:
        show(
            f'<div class="tw-colhead">Reference passage '
            f'({len(reference.split())} words, {minutes} min)</div>'
            f'<div class="tw-ref">{html.escape(reference)}</div>'
        )

        st.write("")

        st.button(
            "Start Test",
            type="primary",
            key=f"start_{key}",
            on_click=_start,
            args=(rkey, skey, tkey, wkey)
        )

        st.caption(
            "The timer starts when you press Start Test. "
            "Type the passage in the box on the right, then press Submit Test."
        )
        return

    end_ts = started + minutes * 60

    _clock(end_ts, minutes * 60)

    left, right = st.columns(2, gap="large")

    left.markdown(
        '<div class="tw-colhead">Reference passage</div>',
        unsafe_allow_html=True
    )

    left.markdown(
        f'<div class="tw-ref">{html.escape(reference)}</div>',
        unsafe_allow_html=True
    )

    right.markdown(
        '<div class="tw-colhead">Type here</div>',
        unsafe_allow_html=True
    )

    right.text_area(
        "Type here",
        key=tkey,
        height=320,
        label_visibility="collapsed",
        placeholder="Start typing here..."
    )

    if st.session_state.pop(wkey, False):
        st.warning("Type something first, then press Submit Test.")

    c1, c2, _ = st.columns([1, 1, 3])

    c1.button(
        "Submit Test",
        type="primary",
        key=f"submit_{key}",
        on_click=_submit,
        args=(reference, passage_id, difficulty, minutes, source, rkey, skey, tkey, wkey)
    )

    c2.button(
        "Restart",
        key=f"restart_{key}",
        on_click=_start,
        args=(rkey, skey, tkey, wkey)
    )

    st.caption(
        f"Backspace {'on' if backspace else 'off'}  |  "
        f"Key sound {'on' if sound else 'off'}"
    )

    _helper(backspace, sound, end_ts)
