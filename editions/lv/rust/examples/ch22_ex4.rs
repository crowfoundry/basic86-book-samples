fn ir_para(n: i32) -> bool {
    n % 2 == 0
}

fn ir_brivdiena(diena: i32) -> bool {
    diena == 6 || diena == 7
}

fn main() {
    println!("{} {}", ir_para(86), ir_para(87));
    for diena in 5..=7 {
        if ir_brivdiena(diena) {
            println!("{diena}. diena: gara pastaiga");
        } else {
            println!("{diena}. diena: vispirms skola");
        }
    }
}
