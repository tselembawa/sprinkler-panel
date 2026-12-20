#ifndef ARION_DISPLAY_H
#define ARION_DISPLAY_H
#include <stdbool.h>
#include <stdint.h>
/* IO-C12 PB5 high disables U13. Feed a debounced key event, not key level.
   Keep mandatory status indicators and event processing independent. */
struct display_timer {
    bool awake;
    uint32_t last_event_ms;
};
static inline bool display_pb5_high(struct display_timer *timer,
                                    uint32_t tick_ms, bool key_event,
                                    bool supply_ok, bool service_allowed)
{
    if (!supply_ok || !service_allowed) {
        timer->awake = false;
    } else if (key_event) {
        timer->last_event_ms = tick_ms;
        timer->awake = true;
    } else if (tick_ms - timer->last_event_ms >= 30000u) {
        timer->awake = false;
    }
    return !timer->awake;
}
#endif
