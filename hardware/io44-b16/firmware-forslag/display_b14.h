#ifndef ARION_DISPLAY_B14_H
#define ARION_DISPLAY_B14_H
#include <stdbool.h>
#include <stdint.h>

/* Kör i en och samma uppgift. Metoder för GPIO och TM1637 ligger i värdprojektet.
 * hold_low=true: sänk SERVICE_BTN med öppen drain. false: hög impedans.
 * Avsluta pågående skrivningar och släpp DIO/CLK innan matningen släpps.
 * Läs knappen bara med släppt utgång. Knappen kan hålla U13 aktiv i hårdvara. */
typedef struct {
    uint32_t started;
    bool holding;
    bool initialized;
    bool wait_release;
} DisplayB14;

typedef struct {
    bool hold_low;
    bool initialize;
    bool blank_and_release_bus;
} DisplayAction;

static inline DisplayAction display_step(DisplayB14 *state, uint32_t now_ms,
                                         bool service_pressed, bool address_changed)
{
    DisplayAction action = {0};
    if (!state->holding && state->wait_release && !service_pressed) {
        state->wait_release = false;
    }
    if (address_changed || (!state->holding && !state->wait_release && service_pressed)) {
        if (!state->holding) {
            state->initialized = false;
        }
        state->holding = true;
        state->started = now_ms;
    }
    uint32_t elapsed = now_ms - state->started;
    if (state->holding && elapsed >= 30000u) {
        action.blank_and_release_bus = true;
        state->holding = false;
        state->initialized = false;
        state->wait_release = true;
    } else if (state->holding && !state->initialized && elapsed >= 25u) {
        action.initialize = true;
        state->initialized = true;
    }
    action.hold_low = state->holding;
    return action;
}
#endif
