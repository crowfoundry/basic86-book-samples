// TASK: The parking meter
// POINTS: 25
// BOOK: 31
// GOAL: Finish the Meter methods: every 10 cents buys 6 minutes (never more
// than 120 on the meter), tick() lets time pass without going below
// zero, expired() says if time is up. Run the morning in main.
// EXPECT:
// After 50 c: 30 min
// 20 min later: 10 min
// After 200 c: 120 min
// 100 min later: 20 min
// 30 min later: 0 min
// Expired: true
// Paid in total: 250 c
// END
struct Meter {
    minutes: u32,
    paid: u32,
}

impl Meter {
    fn new() -> Meter {
        Meter { minutes: 0, paid: 0 }
    }

    fn insert(&mut self, cents: u32) {
        self.paid += cents;
        // TODO: buy minutes, at most 120 on the meter.
    }

    // TODO: tick(&mut self, passed), minutes_left(&self), expired(&self)
}

fn main() {
    let mut meter = Meter::new();
    meter.insert(50);
    // TODO: tick 20, insert 200, tick 100, tick 30, printing after each.
    println!("Paid in total: {} c", meter.paid);
}
