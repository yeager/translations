#include <glib/gi18n.h>
#include <cassert>
#include <cstring>
int main() {
    static constexpr const char *face_button_index_to_name_map[15] = {
        "A",
        "B",
        "X",
        "Y",
        N_("Back"),
        N_("Guide"),
        N_("Start"),
        N_("Left Stick Button"),
        N_("Right Stick Button"),
        N_("White"),
        N_("Black"),
        N_("DPad Up"),
        N_("DPad Down"),
        N_("DPad Left"),
        N_("DPad Right"),
    };

    // Must match g_keyboard_scancode_map[15:]. Each axis requires
    // two keys for the positive and negative direction with the
    // exception of the triggers, which only require one each.
    static constexpr const char *keyboard_stick_index_to_name_map[10] = {
        N_("Left Stick Up"),
        N_("Left Stick Left"),
        N_("Left Stick Right"),
        N_("Left Stick Down"),
        N_("Left Trigger"),
        N_("Right Stick Up"),
        N_("Right Stick Left"),
        N_("Right Stick Right"),
        N_("Right Stick Down"),
        N_("Right Trigger"),
    };

    // Must match controller axis map below.
    static constexpr const char *gamepad_axis_index_to_name_map[6] = {
        N_("Left Stick Axis X"),
        N_("Left Stick Axis Y"),
        N_("Right Stick Axis X"),
        N_("Right Stick Axis Y"),
        N_("Left Trigger Axis"),
        N_("Right Trigger Axis"),
    };


assert(sizeof(face_button_index_to_name_map)/sizeof(char*) == 15);
assert(strcmp(keyboard_stick_index_to_name_map[0], "Left Stick Up") == 0);
assert(strcmp(gamepad_axis_index_to_name_map[5], "Right Trigger Axis") == 0);
}
