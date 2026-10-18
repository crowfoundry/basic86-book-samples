// TASK: Roman numerals
// POINTS: 30
// BOOK: 39
// GOAL: Print 1 to 20 in Roman numerals. Write a function that prints one
// symbol as often as it fits and gives back what is left.
// EXPECT:
// 1 = I
// 2 = II
// 3 = III
// 4 = IV
// 5 = V
// 6 = VI
// 7 = VII
// 8 = VIII
// 9 = IX
// 10 = X
// 11 = XI
// 12 = XII
// 13 = XIII
// 14 = XIV
// 15 = XV
// 16 = XVI
// 17 = XVII
// 18 = XVIII
// 19 = XIX
// 20 = XX
// END
fn roman(n: u32) {
    // TODO: X, IX, V, IV and I, biggest first.
    print!("{n}");
}

fn main() {
    for n in 1..=20 {
        print!("{n} = ");
        roman(n);
        println!();
    }
}
