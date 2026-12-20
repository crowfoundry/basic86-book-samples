struct Member {
    name: String,
    tasks: Vec<u32>,
}

impl Member {
    fn new(name: &str) -> Member {
        Member {
            name: String::from(name),
            tasks: Vec::new(),
        }
    }

    fn solve(&mut self, points: u32) {
        self.tasks.push(points);
    }

    fn points(&self) -> u32 {
        let mut sum = 0;
        for p in &self.tasks {
            sum += *p;
        }
        sum
    }
}

fn main() {
    let mut pia = Member::new("Pia");
    pia.solve(10);
    pia.solve(25);
    pia.solve(15);
    let solved = pia.tasks.len();
    let points = pia.points();
    println!("{} has {points} points", pia.name);
    println!("from {solved} tasks.");
}
