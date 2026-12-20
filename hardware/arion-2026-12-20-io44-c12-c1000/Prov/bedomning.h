/* C11 bench evaluation only. No output control. Call after settling.
 * The caller must qualify the sample and supply commissioned limits.
 * J5 voltage feedback is active low. It never proves load current. */
#ifndef IO44_BEDOMNING_H
#define IO44_BEDOMNING_H
#include <stdbool.h>
#include <stdint.h>

enum j5_reading {
    J5_UNCERTAIN, J5_AUX_MISSING, J5_UNEXPECTED_VOLTAGE,
    J5_OFF, J5_MISSING_VOLTAGE, J5_VOLTAGE_PRESENT
};

static inline enum j5_reading assess_j5(bool stable, bool aux_present,
                                        bool command, bool fb_pin_high)
{
    if (!stable) return J5_UNCERTAIN;
    if (!aux_present) return J5_AUX_MISSING;
    if (!command) return fb_pin_high ? J5_OFF : J5_UNEXPECTED_VOLTAGE;
    return fb_pin_high ? J5_MISSING_VOLTAGE : J5_VOLTAGE_PRESENT;
}

/* Evaluate only a proposed additional bench load. A stable voltage alone
 * cannot distinguish a bypass from a closed isolator. Never derive the
 * independent path confirmation solely from VIN or the gate command. */
struct bench_sample {
    bool valid;
    bool main_path_verified;
    bool power_budget_verified;
    bool fault;
    uint32_t stable_ms;
    uint32_t upstream_mv;
    uint32_t downstream_mv;
};

static inline bool assess_extra_load(struct bench_sample sample,
                                     uint32_t qualified_ms, uint32_t minimum_mv,
                                     uint32_t maximum_mv, uint32_t max_drop_mv)
{
    if (!sample.valid || sample.fault || !sample.main_path_verified ||
        !sample.power_budget_verified || qualified_ms == 0 ||
        sample.stable_ms < qualified_ms || minimum_mv < 20000 ||
        maximum_mv <= minimum_mv) return false;
    uint32_t a = sample.upstream_mv;
    uint32_t b = sample.downstream_mv;
    if (a < minimum_mv || b < minimum_mv || a > maximum_mv || b > maximum_mv)
        return false;
    return (a > b ? a-b : b-a) <= max_drop_mv;
}
#endif
