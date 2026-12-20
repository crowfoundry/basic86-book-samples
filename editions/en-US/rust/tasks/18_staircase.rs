// TASK: Broken staircase
// POINTS: 20
// BOOK: 18
// GOAL: Climb 20 steps three at a time with loop. Step 9 is broken: skip it
// with continue. Stop with break when you reach the top and count the
// jumps.
// EXPECT:
// Jump 1: step 3
// Jump 2: step 6
// Step 9 is broken, jump again
// Jump 3: step 12
// Jump 4: step 15
// Jump 5: step 18
// Top reached on step 21
// 6 jumps
// END
fn main() {
    let top = 20;
    let mut step = 0;
    loop {
        step += 3;
        // TODO: skip step 9, count jumps, stop at the top.
        if step >= top {
            break;
        }
    }
    println!("{step}");
}
