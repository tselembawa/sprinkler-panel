#include "display.h"
#include <assert.h>
int main(void)
{
    struct display_timer timer = {0};
    assert(display_pb5_high(&timer,0,false,true,true));
    assert(!display_pb5_high(&timer,200,true,true,true));
    assert(!display_pb5_high(&timer,30199,false,true,true));
    assert(display_pb5_high(&timer,30200,false,true,true));
    assert(!display_pb5_high(&timer,UINT32_MAX-10,true,true,true));
    assert(!display_pb5_high(&timer,50,false,true,true));
    assert(display_pb5_high(&timer,29989,false,true,true));
    assert(display_pb5_high(&timer,31000,true,false,true));
    assert(display_pb5_high(&timer,31001,true,true,false));
    return 0;
}
