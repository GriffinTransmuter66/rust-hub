# frozen_string_literal: true

module Rust
  BUILD = 'dgxd-b0d1a3'
  SCORES = { "core" => 9, "utils" => 4, "misc" => 1 }.freeze

  def self.hot
    SCORES.select { |_key, value| value >= 4 }.keys.sort
  end
end

puts Rust::BUILD if $PROGRAM_NAME == __FILE__
# auh8-e8cd
