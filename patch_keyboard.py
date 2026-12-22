from pathlib import Path
p = Path("minui-keyboard.c")
s = p.read_text()
old = "    else if (PAD_justReleased(BTN_SELECT))"
assert s.count(old) == 1
s = s.replace(old, """    else if (PAD_justReleased(BTN_L1) || PAD_justReleased(BTN_R1))
    {
        if (PAD_justReleased(BTN_L1))
            state->keyboard.layout = state->keyboard.layout == 1 ? 0 : 1;
        else
            state->keyboard.layout = state->keyboard.layout == 2 ? 0 : 2;
        current_layout = get_current_layout(state);
        cursor_rescue(state, current_layout, max_row);
    }
""" + old)
p.write_text(s)
