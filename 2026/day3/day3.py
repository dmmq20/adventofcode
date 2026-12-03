def find_sqrs(pt, grid):
  r, c = pt
  total = 0
  for i in range(1, len(grid)):
    east, south, seast = (r, c+i), (r+i, c), (r+i, c+i)
    if any(a >= len(grid) or b >= len(grid[0]) for a, b in [east, south, seast]):
      break
    total += all(grid[a][b] == '#' for a, b in [east, south, seast])

  return total

def pt1(IN):
  grid = [list(row) for row in IN.splitlines()]
  ans = 0
  for r in range(len(grid)):
    for c in range(len(grid[r])):
      if grid[r][c] == '#':
        ans += find_sqrs((r, c), grid)
  
  return ans

assert pt1('''#..#
.##.
.##.
#..#''') == 2

assert pt1('''#.#.#
.....
#.#.#
.....
#.#.#''') == 5

assert pt1('''#####
#####
#####
#####
#####''') == 30
