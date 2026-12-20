struct Meter {
    minutes: u32,
    paid: u32,
}

impl Meter {
    fn new() -> Meter {
        Meter { minutes: 0, paid: 0 }
    }

    fn insert(&mut self, cents: u32) {
        // 10 cents buy 6 minutes; 2 hours at most
        self.paid += cents;
        self.minutes += cents / 10 * 6;
        if self.minutes > 120 {
            self.minutes = 120;
        }
    }

    fn tick(&mut self, passed: u32) {
        if passed >= self.minutes {
            self.minutes = 0;
        } else {
            self.minutes -= passed;
        }
    }

    fn minutes_left(&self) -> u32 {
        self.minutes
    }

    fn expired(&self) -> bool {
        self.minutes == 0
    }
}

fn main() {
    let mut meter = Meter::new();
    meter.insert(50);
    println!("After 50 c: {} min", meter.minutes);
    meter.tick(20);
    println!("20 min later: {} min", meter.minutes);
    meter.insert(200);
    println!("After 200 c: {} min", meter.minutes);
    meter.tick(100);
    println!("100 min later: {} min", meter.minutes);
    meter.tick(30);
    let left = meter.minutes_left();
    println!("30 min later: {left} min");
    println!("Expired: {}", meter.expired());
    println!("Paid in total: {} c", meter.paid);
}
