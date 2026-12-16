FIRST_BAD = 4  # the tests change this


def is_bad_version(version):
  # Given: True if this version is bad.
  return version >= FIRST_BAD


def first_bad_version(n):
  # Versions are numbered 1 to n. Return the first bad one.
  left, right = 1, n
  while left < right:
    mid = left + (right - left) // 2
    if is_bad_version(mid):
      right = mid
    else:
      left = mid + 1
  return left


print(first_bad_version(5))  # 4