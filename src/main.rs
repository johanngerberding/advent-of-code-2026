use std::env;
use std::fs;
use std::collections::HashMap;

fn main() {
    let args: Vec<String> = env::args().collect();
    let path = &args[1];
    let part = &args[2];

    let input = fs::read_to_string(path).expect("Could not read {path}");
    let lines: Vec<&str> = input.lines().collect();

    let mut counts: HashMap<&str, usize> = HashMap::new();
    for l in &lines {
        *counts.entry(l).or_insert(0) += 1;
    } 
    let mut v: Vec<(&str, usize)> = counts.into_iter().collect();
    
    if part == "1" {
        v.sort_by(|a, b| b.1.cmp(&a.1));
        let part1: i64 = v.iter().take(3).map(|(key, _)| key.parse::<i64>().unwrap()).product();
        println!("Part 1: {part1}"); 
    } else {
        v.sort_by(|a, b| a.1.cmp(&b.1));
        let part2: i64 = v.iter().take(3).map(|(key, _)| key.parse::<i64>().unwrap()).product();
        println!("Part 2: {part2}");   
    }

     
}
