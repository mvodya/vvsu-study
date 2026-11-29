#include <filesystem>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string_view>

std::string_view actionName(char frame) {
  switch (frame) {
    case '>': return "RIGHT";
    case '^': return "JUMP";
    case '<': return "LEFT";
    case '.': return "WAIT";
    default: throw std::runtime_error{"Unknown action"};
  }
}

void writeReplay(const std::filesystem::path &filePath) {
  constexpr std::string_view frames = ">>>^<<..>>>>>^^...<<<<..>>>>^>>...<<^>>>>>>.";
  std::ofstream output{filePath};
  if (!output) throw std::runtime_error{"Failed to open " + filePath.string()};

  std::size_t first = 0;
  while (first < frames.size()) {
    auto next = first + 1;
    while (next < frames.size() && frames[next] == frames[first]) next++;
    output << actionName(frames[first]) << ' ' << next - first << '\n';
    first = next;
  }

  output.close();
  if (!output) throw std::runtime_error{"Failed to write " + filePath.string()};
}

std::filesystem::path outputDirectoryFromArguments(int argc, char *argv[]) {
  if (argc > 2) throw std::runtime_error{"Usage: generate_lab_11_data [output-directory]"};
  if (argc == 2) return argv[1];
  return std::filesystem::path{CPP_COURSE_LABS_DIR} / "11-iterators-ranges";
}

int main(int argc, char *argv[]) {
  try {
    const auto directory = outputDirectoryFromArguments(argc, argv);
    std::filesystem::create_directories(directory);
    const auto filePath = directory / "replay.txt";
    writeReplay(filePath);
    std::cout << "Generated " << filePath << '\n';
  } catch (const std::exception &error) {
    std::cerr << error.what() << '\n';
    return 1;
  }
}
