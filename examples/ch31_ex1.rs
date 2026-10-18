struct Bowl {
    biscuits: u32,
    size: u32,
}

impl Bowl {
    fn new(size: u32) -> Bowl {
        Bowl { biscuits: 0, size }
    }

    fn is_full(&self) -> bool {
        self.biscuits == self.size
    }

    fn add(&mut self, n: u32) {
        self.biscuits += n;
        if self.biscuits > self.size {
            self.biscuits = self.size;
        }
    }
}

fn main() {
    let mut bowl = Bowl::new(5);
    bowl.add(3);
    let full = bowl.is_full();
    println!("{} in, full: {full}", bowl.biscuits);
    bowl.add(4);
    let full = bowl.is_full();
    println!("{} in, full: {full}", bowl.biscuits);
}
