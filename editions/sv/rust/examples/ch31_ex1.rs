struct Skal {
    kex: u32,
    storlek: u32,
}

impl Skal {
    fn ny(storlek: u32) -> Skal {
        Skal { kex: 0, storlek }
    }

    fn ar_full(&self) -> bool {
        self.kex == self.storlek
    }

    fn lagg_till(&mut self, n: u32) {
        self.kex += n;
        if self.kex > self.storlek {
            self.kex = self.storlek;
        }
    }
}

fn main() {
    let mut skal = Skal::ny(5);
    skal.lagg_till(3);
    let full = skal.ar_full();
    println!("{} i, full: {full}", skal.kex);
    skal.lagg_till(4);
    let full = skal.ar_full();
    println!("{} i, full: {full}", skal.kex);
}
