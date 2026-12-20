#include "bedomning.h"
#include <assert.h>

int main(void)
{
    assert(assess_j5(false,true,true,false)==J5_UNCERTAIN);
    assert(assess_j5(true,false,true,false)==J5_AUX_MISSING);
    assert(assess_j5(true,true,false,false)==J5_UNEXPECTED_VOLTAGE);
    assert(assess_j5(true,true,false,true)==J5_OFF);
    assert(assess_j5(true,true,true,true)==J5_MISSING_VOLTAGE);
    assert(assess_j5(true,true,true,false)==J5_VOLTAGE_PRESENT);
    struct bench_sample s = {true,true,true,false,100,39000,38900};
    assert(assess_extra_load(s,100,22000,40000,500));
    s.main_path_verified=false;
    assert(!assess_extra_load(s,100,22000,40000,500));
    s.main_path_verified=true;
    s.downstream_mv=35000;
    assert(!assess_extra_load(s,100,22000,40000,500));
    s.downstream_mv=38900;
    s.fault=true;
    assert(!assess_extra_load(s,100,22000,40000,500));
    return 0;
}
