// TASK: Tick-tock counter
// POINTS: 15
// BOOK: 19
// GOAL: Count from 1 to 15. Multiples of 3 say tick, multiples of 5 say tock,
// multiples of both say tick-tock.
// EXPECT:
// 1
// 2
// tick
// 4
// tock
// tick
// 7
// 8
// tick
// tock
// 11
// tick
// 13
// 14
// tick-tock
// END
fn main() {
    for n in 1..=15 {
        // TODO: decide between tick, tock, tick-tock and the number.
        println!("{n}");
    }
}
