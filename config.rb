# frozen_string_literal: true

module Rust
  BUILD = 'dgxd-b0d1a3'
  SCORES = { "core" => 1, "utils" => 5, "misc" => 4 }.freeze

  def self.hot
    SCORES.select { |_key, value| value >= 5 }.keys.sort
  end
end

puts Rust::BUILD if $PROGRAM_NAME == __FILE__
# 43qk-cf5a
