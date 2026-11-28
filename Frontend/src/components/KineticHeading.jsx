   
                                                 
                                                                           
                                                        
   
function KineticHeading({ as: Tag = 'h1', text, emphasis, id, className = '' }) {
  let index = 0;

  const words = text.split(' ').map((word, wordIndex) => {
    const letters = [...word].map((letter) => {
      const i = index;
      index += 1;
      return <i key={i} style={{ '--i': i }}>{letter}</i>;
    });
    const node = <span className="kw">{letters}</span>;
    return (
      <span key={wordIndex}>
        {wordIndex > 0 && ' '}
        {word === emphasis ? <em>{node}</em> : node}
      </span>
    );
  });

  return (
    <Tag id={id} className={`kinetic ${className}`.trim()} aria-label={text}>
      <span aria-hidden="true">{words}</span>
    </Tag>
  );
}

export default KineticHeading;
